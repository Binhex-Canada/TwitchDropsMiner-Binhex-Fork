# Changelog

## 16.0.8-mac-arm64 · December 20, 2026

### What's new in 16.0.8

- Progress corrections stay between zero and the required minutes. Excluded games stay hidden even if they are also on your priority list, unless you turn on the excluded-games filter.
- Fixed stale channel highlights during reload, duplicate list selections, invalid proxy ports and background tasks left waiting on shutdown.
- The watched channel now has readable text in both themes. The minimum window size follows theme changes.
- Cards requesting the same artwork share a download. Closing one card leaves the others running. Missing or broken images can be retried, and different solid-color icons stay distinct.
- Optional file logging rotates at 5 MiB and keeps three backups.
- Automated regression tests run before packaging in GitHub Actions using Python 3.12.

Thanks to [Noa3](https://github.com/Noa3) for the fixes proposed in [#1244](https://github.com/DevilXD/TwitchDropsMiner/pull/1244) and [#1242](https://github.com/DevilXD/TwitchDropsMiner/pull/1242). The shared image download and log rotation work also draws on ideas from [#1222](https://github.com/DevilXD/TwitchDropsMiner/pull/1222).

### Dependencies and compatibility

- Upgraded Pillow from 12.3.0 to 13.0.0 for image processing security fixes.
- Upgraded setuptools from 84.0.0 to 84.2.1. The advisory affecting the previous version concerned legacy wheel installation on Windows.
- Raised the minimum versions in requirements.txt. Building from source now requires Python 3.11 or newer. The app bundles Python 3.12.16.
- Tested on macOS 27.3 (26C62). The minimum remains macOS 27.0.
- Checked 32 installed Python packages against PyPI and OSV on December 20, 2026. Neither returned a known vulnerability for the updated versions.
