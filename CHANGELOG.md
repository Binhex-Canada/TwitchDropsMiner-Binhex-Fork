# Changelog

## 16.0.9-mac-arm64 · December 29, 2026

### What's new in 16.0.9

- One stream or campaign that Twitch refuses or sends no data for no longer closes the app. It's skipped, and the miner carries on.
- Expired stream links are renewed right away, and a stream server that doesn't answer can't hold up mining for more than a minute.
- Reload and logout requests made while the miner is busy are no longer lost. A lost hourly reload could also stop all later ones.
- If the watched channel changes to a lower priority game, the miner looks for a better channel.
- An expired login is now cleared fully, so the browser login opens instead of an error.
- More of Twitch's temporary errors are retried, and ended campaigns no longer stay in memory.
- Added the missing Hungarian translations.
- Redrew the app icon with more detail, in light and dark versions.
- The macOS About window now mentions this fork and links to it and the original project.

Thanks to [alex-messer](https://github.com/alex-messer/TwitchDropTimeMiner), [davidcristian](https://github.com/davidcristian/TwitchDropsMiner), [DavidYaacov](https://github.com/DavidYaacov/TwitchDropsMiner), [Ephemeral-Dust](https://github.com/Ephemeral-Dust/TwitchDropsMiner), [kdcao1](https://github.com/kdcao1/TwitchDropsMiner) and [NobodySan97](https://github.com/NobodySan97/TwitchDropsMiner), whose forks these fixes are adapted from, and to robot2006 for the [Hungarian translations](https://github.com/DevilXD/TwitchDropsMiner/pull/1239).

### Dependencies and compatibility

- Upgraded zendriver, used for browser login, from 0.18.0 to 0.20.1.
- Upgraded pyobjc from 12.2.2 to 13.1, multidict from 7.1.0 to 7.3.0, idna from 3.20 to 3.22 and truststore from 0.10.4 to 0.10.5.
- Checked 32 installed Python packages against PyPI and OSV on December 29, 2026. The only known vulnerability is [CVE-2026-137940](https://github.com/python-pillow/Pillow/security/advisories/GHSA-rr9w-vmjp-9cg9) in Pillow 13.0.0, which has no fixed release yet. It needs ImageMath division, which the app doesn't use.
- Tested on macOS 27.3.1 (26C91). The minimum remains macOS 27.0.
- Removed the unused Windows and Linux build files from the source code.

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
