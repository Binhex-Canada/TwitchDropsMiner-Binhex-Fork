"""Offline checks. No login, live Twitch requests or saved user settings required."""
import asyncio
import io
import logging
import os
import tempfile
import unittest
from contextlib import asynccontextmanager
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import Mock, patch

from PIL import Image

import cache
import gui
from channel import Channel
from inventory import TimedDrop
from utils import rotating_log_handler


class UIRegressionTests(unittest.TestCase):
    def test_minutes_are_clamped_after_server_corrections(self):
        for delta, expected in [(-5, 0), (-1, 1), (0, 2), (100, 30)]:
            drop = NS(real_current_minutes=2, required_minutes=30,
                      extra_current_minutes=4, _on_state_changed=Mock())
            TimedDrop._update_real_minutes(drop, delta)
            self.assertEqual((drop.real_current_minutes, drop.extra_current_minutes), (expected, 0))
            drop._on_state_changed.assert_called_once()

    def test_exclusion_wins_even_for_priority_games(self):
        settings = NS(priority_mode=gui.PriorityMode.PRIORITY_ONLY,
                      priority=["Example"], exclude={"Example"})
        filters = {name: NS(get=lambda: False)
                   for name in ("not_linked", "expired", "excluded", "upcoming", "finished")}
        view = NS(_settings=settings, _filters=filters)
        campaign = NS(required_minutes=10, eligible=True, active=True, finished=False,
                      game=NS(name="Example"))
        self.assertFalse(gui.InventoryOverview._is_visible(view, campaign))
        filters["excluded"].get = lambda: True
        self.assertTrue(gui.InventoryOverview._is_visible(view, campaign))

    def test_bad_proxy_port_does_not_disable_validation(self):
        entry = Mock()
        settings = NS()
        entry.get.side_effect = ["http://localhost:bad", "http://localhost:8080"]
        self.assertFalse(gui.proxy_validate(entry, settings))
        entry.clear.assert_called_once()
        self.assertTrue(gui.proxy_validate(entry, settings))
        self.assertEqual(settings.proxy.port, 8080)

    def test_duplicate_settings_selection_replaces_old_selection(self):
        for name in ("priority", "exclude"):
            panel = Mock()
            panel._settings = NS(priority=["A", "B"], exclude={"A", "B"})
            getattr(panel, "_" + name + "_entry").get.return_value = "B"
            box = getattr(panel, "_" + name + "_list")
            box.get.return_value = ["A", "B"]
            getattr(gui.SettingsPanel, name + "_add")(panel)
            box.selection_clear.assert_called_once_with(0, "end")
            box.selection_set.assert_called_once_with(1)

    def test_missing_channel_during_reload(self):
        view = NS(_table=Mock(), _channel_map={}, clear_watching=Mock())
        gui.ChannelList.set_watching(view, NS(iid="42"))
        view._table.item.assert_not_called()
        view._channel_map["42"] = Mock()
        gui.ChannelList.set_watching(view, NS(iid="42"))
        view._table.item.assert_called_once_with("42", tags="watching")

    def test_removing_channel_cancels_pending_check(self):
        pending = Mock()
        channel = NS(_pending_stream_up=pending, _gui_channels=Mock())
        Channel.remove(channel)
        pending.cancel.assert_called_once()
        self.assertIsNone(channel._pending_stream_up)

    def test_watched_channel_palette(self):
        view = NS(_table=Mock())
        for dark, fg, bg in [(True, "#e6e6e6", "#384b60"), (False, "#000000", "#c6e1fa")]:
            gui.ChannelList.configure_theme(view, dark=dark, fg=fg)
            view._table.tag_configure.assert_called_with("watching", foreground=fg, background=bg)

    def test_rotation_retains_only_three_backups(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "log.txt"
            handler = rotating_log_handler(path)
            try:
                self.assertEqual(handler.maxBytes, 5 * 1024 ** 2)
                handler.maxBytes = 12
                for n in range(8):
                    handler.emit(logging.makeLogRecord({"msg": f"record {n}"}))
            finally:
                handler.close()
            self.assertEqual(len(list(path.parent.iterdir())), 4)
            for index, suffix in enumerate(["", ".1", ".2", ".3"]):
                file = path.with_name(path.name + suffix)
                self.assertEqual(file.read_text().strip(), f"record {7-index}")
                if os.name == "posix":
                    self.assertEqual(file.stat().st_mode & 0o777, 0o600)


class AsyncRegressionTests(unittest.IsolatedAsyncioTestCase):
    async def test_cancelled_wait_does_not_leave_children(self):
        manager = NS(_close_requested=asyncio.Event())
        before = asyncio.all_tasks()
        waiting = asyncio.create_task(gui.GUIManager.coro_unless_closed(manager, asyncio.Event().wait()))
        await asyncio.sleep(0)
        waiting.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await waiting
        self.assertFalse(asyncio.all_tasks() - before)

    async def test_result_and_close(self):
        manager = NS(_close_requested=asyncio.Event())
        result = await gui.GUIManager.coro_unless_closed(manager, asyncio.sleep(0, result=42))
        self.assertEqual(result, 42)
        manager._close_requested.set()
        with self.assertRaises(gui.ExitRequest):
            await gui.GUIManager.coro_unless_closed(manager, asyncio.Event().wait())


def png(color):
    data = io.BytesIO()
    Image.new("RGB", (4, 4), color).save(data, "PNG")
    return data.getvalue()


class ImageRegressionTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.multiple(cache, CACHE_PATH=self.folder,
                                         CACHE_DB=self.folder / "mapping.json",
                                         PhotoImage=lambda master, image: image))
        self.requests = []
        self.ready = asyncio.Event()
        self.ready.set()
        self.responses = [(200, png("red"))]

        @asynccontextmanager
        async def request(method, url):
            self.requests.append(url)
            await self.ready.wait()
            status, content = self.responses.pop(0)
            yield NS(status=status, read=lambda: asyncio.sleep(0, result=content))

        self.manager = NS(_twitch=NS(request=request), _root=None)
        self.images = cache.ImageCache(self.manager)

    async def test_shared_download_survives_one_cancellation(self):
        self.ready.clear()
        tasks = [asyncio.create_task(self.images.get("a", size)) for size in
                 [(10, 10), (8, 8), (8, 8), (6, 6)]]
        await asyncio.sleep(0)
        tasks[0].cancel()
        self.ready.set()
        with self.assertRaises(asyncio.CancelledError):
            await tasks[0]
        a, b, c = await asyncio.gather(*tasks[1:])
        self.assertIs(a, b)
        self.assertEqual(c.size, (6, 6))
        self.assertEqual(self.requests, ["a"])
        self.assertFalse(self.images._pending)

    async def test_distinct_downloads_and_flat_colors_remain_independent(self):
        self.responses.append((200, png("blue")))
        self.ready.clear()
        tasks = [asyncio.create_task(self.images.get(key)) for key in ("a", "b")]
        try:
            for _ in range(5):
                await asyncio.sleep(0)
            self.assertCountEqual(self.requests, ["a", "b"])
        finally:
            self.ready.set()
        a, b = await asyncio.gather(*tasks)
        self.assertNotEqual(a.getpixel((0, 0)), b.getpixel((0, 0)))

    async def test_failed_downloads_are_shared_then_retried(self):
        self.responses[:0] = [(503, b""), (404, b""), (200, b"broken")]
        for _ in range(3):
            await asyncio.gather(self.images.get("a"), self.images.get("a"))
            self.assertNotIn("a", self.images._hashes)
            self.assertFalse(list(self.folder.iterdir()))
        self.assertEqual((await self.images.get("a")).getpixel((0, 0)), (255, 0, 0))
        self.assertEqual(len(self.requests), 4)

    async def test_disk_cache_reload_and_corruption(self):
        await self.images.get("a")
        self.images.save()
        await cache.ImageCache(self.manager).get("a")
        self.assertEqual(len(self.requests), 1)
        next(self.folder.glob("*.png")).write_bytes(b"bad data")
        self.responses.append((200, png("blue")))
        image = await cache.ImageCache(self.manager).get("a")
        self.assertEqual(image.getpixel((0, 0)), (0, 0, 255))
        self.assertEqual(len(self.requests), 2)
