from __future__ import annotations

import asyncio
import hashlib
from datetime import datetime, timedelta, timezone

import io
import json
from collections import OrderedDict
from typing import Dict, TypedDict, NewType, TYPE_CHECKING

from utils import json_load, json_save
from constants import URLType, CACHE_PATH, CACHE_DB

from PIL import Image as Image_module
from PIL.ImageTk import PhotoImage


if TYPE_CHECKING:
    from gui import GUIManager
    from PIL.Image import Image
    from typing_extensions import TypeAlias


ImageHash = NewType("ImageHash", str)
ImageSize: TypeAlias = "tuple[int, int]"


class ExpiringHash(TypedDict):
    hash: ImageHash
    expires: datetime


Hashes = Dict[URLType, ExpiringHash]
default_database: Hashes = {}


class ImageCache:
    LIFETIME = timedelta(days=7)
    MAX_MEMORY_IMAGES = 128
    MAX_MEMORY_PHOTOS = 256

    def __init__(self, manager: GUIManager) -> None:
        self._root = manager._root
        self._twitch = manager._twitch
        cleanup: bool = False
        CACHE_PATH.mkdir(parents=True, exist_ok=True)
        try:
            self._hashes: Hashes = json_load(CACHE_DB, default_database, merge=False)
        except json.JSONDecodeError:
            # if we can't load the mapping file, delete all existing files,
            # then reinitialize the image cache anew
            cleanup = True
            self._hashes = default_database.copy()
        self._images: OrderedDict[ImageHash, Image] = OrderedDict()
        self._photos: OrderedDict[tuple[ImageHash, ImageSize], PhotoImage] = OrderedDict()
        # Only live downloads are retained. All sizes of one URL share a decode.
        self._pending: dict[URLType, asyncio.Task[tuple[ImageHash, Image] | None]] = {}
        self._altered: bool = False
        # cleanup the URLs
        hash_counts: dict[ImageHash, int] = {}
        now = datetime.now(timezone.utc)
        for url, hash_dict in list(self._hashes.items()):
            img_hash = hash_dict["hash"]
            if img_hash not in hash_counts:
                hash_counts[img_hash] = 0
            # Older builds cached the white error tile under this average hash.
            if now >= hash_dict["expires"] or img_hash == "f" * 25 + ".png":
                del self._hashes[url]
                self._altered = True
            else:
                hash_counts[img_hash] += 1
        for img_hash, count in hash_counts.items():
            if count == 0:
                # hashes come with an extension already
                CACHE_PATH.joinpath(img_hash).unlink(missing_ok=True)
                # NOTE: The hashes are deleted from self._hashes above
        if cleanup:
            # This cleanups the cache folder from unused PNG files
            orphans = [
                file.name for file in CACHE_PATH.glob("*.png") if file.name not in hash_counts
            ]
            for filename in orphans:
                CACHE_PATH.joinpath(filename).unlink(missing_ok=True)

    def save(self, *, force: bool = False) -> None:
        if self._altered or force:
            json_save(CACHE_DB, self._hashes, sort=True)

    def _new_expires(self) -> datetime:
        return datetime.now(timezone.utc) + self.LIFETIME

    def _remember(self, key: ImageHash, image: Image) -> None:
        self._images[key] = image
        self._images.move_to_end(key)
        while len(self._images) > self.MAX_MEMORY_IMAGES:
            self._images.popitem(last=False)

    def _cached(self, url: URLType) -> tuple[ImageHash, Image] | None:
        entry = self._hashes.get(url)
        if entry is None:
            return None
        key = entry["hash"]
        image = self._images.get(key)
        if image is None:
            try:
                image = Image_module.open(CACHE_PATH / key)
                image.load()
            except (OSError, ValueError):
                del self._hashes[url]
                self._altered = True
                return None
            self._remember(key, image)
        else:
            self._images.move_to_end(key)
        entry["expires"] = self._new_expires()
        self._altered = True
        return key, image

    async def _download(self, url: URLType) -> tuple[ImageHash, Image] | None:
        try:
            async with self._twitch.request("GET", url) as response:
                if response.status != 200:
                    return None
                data = await response.read()
            image = Image_module.open(io.BytesIO(data))
            image.load()
        except Exception:
            # Transient HTTP and decode failures must never become persistent artwork.
            return None

        # The old luminance hash collided for unrelated flat-colour icons.
        key = ImageHash(hashlib.sha256(data).hexdigest() + ".png")
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA")
        self._remember(key, image)
        try:
            image.save(CACHE_PATH / key)
        except OSError:
            return key, image  # The image is still usable if the disk is full.
        self._hashes[url] = {"hash": key, "expires": self._new_expires()}
        self._altered = True
        return key, image

    async def get(self, url: URLType, size: ImageSize | None = None) -> PhotoImage:
        result = self._cached(url)
        if result is None:
            task = self._pending.get(url)
            if task is None:
                task = asyncio.create_task(self._download(url))
                self._pending[url] = task
                task.add_done_callback(lambda _: self._pending.pop(url, None))
            # Closing one campaign card must not cancel another card's download.
            result = await asyncio.shield(task)
        if result is None:
            blank = Image_module.new("RGB", size or (10, 10), "white")
            return PhotoImage(master=self._root, image=blank)
        img_hash, image = result
        if size is None:
            size = image.size
        photo_key = (img_hash, size)
        if photo_key in self._photos:
            self._photos.move_to_end(photo_key)
            return self._photos[photo_key]
        if image.size != size:
            try:
                image = image.resize(size, Image_module.Resampling.LANCZOS)
            except OSError:
                # broken image data surfaced during resize; fall back to blank placeholder
                image = Image_module.new("RGB", size, (255, 255, 255))
        self._photos[photo_key] = photo = PhotoImage(master=self._root, image=image)
        self._photos.move_to_end(photo_key)
        while len(self._photos) > self.MAX_MEMORY_PHOTOS:
            self._photos.popitem(last=False)
        return photo
