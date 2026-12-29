<div align="center">

<img src="docs/icon.png" width="160" alt="App icon: a pickaxe over teal crystals">

# Twitch Drops Miner for Mac

**Earns timed Twitch drops for you, claims them, and switches channels automatically, without playing any video.**<br>
A native app for Apple Silicon Macs running macOS 27 or newer.

### [⬇ Download the latest version](https://github.com/Binhex-Canada/TwitchDropsMiner-Binhex-Fork/releases/latest)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/main-dark.png">
  <img alt="Main tab: mining a drop, with campaign and drop progress and the channel list" src="docs/screenshots/main-light.png">
</picture>

</div>

### Install

1. [Download the latest version](https://github.com/Binhex-Canada/TwitchDropsMiner-Binhex-Fork/releases/latest): get the `mac-arm64.zip` file under **Assets**, and open it to unzip the app.
2. Drag the app to your **Applications** folder.
3. The app isn't notarized by Apple, so macOS blocks the first launch. Open it once, then go to **System Settings > Privacy & Security** and click **Open Anyway**. If that doesn't work, see [Notes about the macOS build](#notes-about-the-macos-build).
4. Log in to Twitch in the browser window that opens.

> This is a fork (Binhex-Fork) of [DevilXD/TwitchDropsMiner](https://github.com/DevilXD/TwitchDropsMiner), created by DevilXD and contributors, and based on the work from [pull request #1180](https://github.com/DevilXD/TwitchDropsMiner/pull/1180). It isn't affiliated with or endorsed by DevilXD. The original code is licensed under the MIT License, see [LICENSE](LICENSE). For Windows, Linux or Intel Macs, use the [original project](https://github.com/DevilXD/TwitchDropsMiner).

### Compatibility:

- **Mac:** Apple Silicon only (M1 or newer). Intel Macs are not supported.
- **macOS:** macOS 27 or newer; tested on macOS 27.3. The Python, Tk and OpenSSL libraries inside the app are built for macOS 27, so it won't start on older versions.
- **Rosetta:** not needed. The app and every library inside it are native arm64.
- **Signing:** the app isn't signed with an Apple Developer ID or notarized, so macOS blocks the first launch. See [Notes about the macOS build](#notes-about-the-macos-build) for the one-time fix.
- **Your data:** settings, login and cache live in `~/Library/Application Support/TwitchDropsMiner`, so replacing the app with a new version keeps them.
- **Browser:** logging in needs Google Chrome installed (Chromium, Brave or Microsoft Edge also work).

### What's new in 16.0.9

See the [changelog](CHANGELOG.md) for the full release notes.

- One stream or campaign that Twitch refuses or sends no data for no longer closes the app. It's skipped, and the miner carries on.
- Expired stream links are renewed right away, and a stream server that doesn't answer can't hold up mining for more than a minute.
- Reload and logout requests made while the miner is busy are no longer lost. A lost hourly reload could also stop all later ones.
- If the watched channel changes to a lower priority game, the miner looks for a better channel.
- An expired login is now cleared fully, so the browser login opens instead of an error.
- More of Twitch's temporary errors are retried, and ended campaigns no longer stay in memory.
- Added the missing Hungarian translations.
- Redrew the app icon with more detail, in light and dark versions.
- The macOS About window now mentions this fork and links to it and the original project.
- Updated the bundled Python packages, including the one used for browser login.

Thanks to [alex-messer](https://github.com/alex-messer/TwitchDropTimeMiner), [davidcristian](https://github.com/davidcristian/TwitchDropsMiner), [DavidYaacov](https://github.com/DavidYaacov/TwitchDropsMiner), [Ephemeral-Dust](https://github.com/Ephemeral-Dust/TwitchDropsMiner), [kdcao1](https://github.com/kdcao1/TwitchDropsMiner) and [NobodySan97](https://github.com/NobodySan97/TwitchDropsMiner), whose forks these fixes are adapted from, and to robot2006 for the [Hungarian translations](https://github.com/DevilXD/TwitchDropsMiner/pull/1239).

### Earlier changes in this fork

- **Fixes from 16.0.8:** progress corrections, excluded games, channel highlights, duplicate list selections, proxy ports, shutdown and theme readability. Cards share artwork downloads, and optional log files are limited in size. Thanks to [Noa3](https://github.com/Noa3) for [#1244](https://github.com/DevilXD/TwitchDropsMiner/pull/1244) and [#1242](https://github.com/DevilXD/TwitchDropsMiner/pull/1242); some of the work also draws on ideas from [#1222](https://github.com/DevilXD/TwitchDropsMiner/pull/1222).
- **Remembers the window's position and size** between launches, on any connected display. If that display is gone, the window opens in the default spot instead (idea from [Nagyhoho1234's fork](https://github.com/Nagyhoho1234/TwitchDropsMiner)).
- **Your login is better protected:** the cookies file that holds your Twitch login, and the settings file, can now only be read by your own macOS user account, and debug logs no longer contain your login token, passwords or proxy credentials. Settings are also written fully to disk before replacing the old file, so a crash can't leave it empty (from [shaolinnexus's fork](https://github.com/shaolinnexus/TwitchDropsMiner)).
- **Waits when Twitch says "too many requests"** and tries again (after the delay Twitch asks for, if it gives one), instead of treating it as a failed request (from [shaolinnexus's fork](https://github.com/shaolinnexus/TwitchDropsMiner)).
- **New login through your browser** (from upstream): Twitch stopped giving out login codes to the Android app client, and the TV client this fork switched to gets no campaign list from Twitch. The app now logs in as the Android app again, by opening a Chrome window on the Twitch login page; once you've logged in, the window closes by itself. Updating from 16.0.4 or older asks you to log in once more.
- **Campaign list and link status straight from Twitch again:** with the new login, Twitch returns every campaign and whether your account is linked, so the third-party catalog (`drops.sunkwi.com`) is no longer contacted.
- **Stops wasting time on campaigns that earn nothing** (Settings toggle, on by default): if a never-started campaign gets no progress confirmed by Twitch for 10 minutes of watching, it's set aside for 3 hours and the next campaign is mined instead. You get a message with the account link, the Inventory tab shows "No progress - check linking", and it's only mined again earlier if there's nothing else to mine. Pressing Reload in Settings gives every campaign a fresh try.
- **New tab switcher:** the Main / Inventory / Settings / Help tabs are now a single capsule-shaped switcher, replacing the native tabs that looked like overlapping buttons in dark mode. The Help tab also links to this fork's repository.
- **New progress bars:** rounded, moving smoothly through each minute instead of jumping, green when complete, with the campaign bar split into one segment per drop. Minutes the miner has only guessed (Twitch hasn't confirmed them yet) are drawn in a lighter shade.
- Native macOS arm64 build, packaged as a one-dir `.app` for faster startup.
- **Settings, login and cache now survive upgrades:** app data lives in `~/Library/Application Support/TwitchDropsMiner`, so replacing the `.app` no longer wipes them.
- Fixes: inventory reload crash (missing import), macOS combobox selections being cleared, squished macOS tabs.
- Includes the work from upstream PR #1180.
- Window title and About box show the fork name and version.
- macOS-style app icon (rounded box) that stays the same in the Dock whether the app is running or not.
- **Smarter campaign picking:** campaigns whose drops can no longer finish before they end are skipped when something else can be mined (on by default, can be turned off in Settings; patch by [@kdcao1](https://github.com/kdcao1), from upstream [PR #1202](https://github.com/DevilXD/TwitchDropsMiner/pull/1202)).
- **Keeps your Mac awake while mining** (Settings toggle, on by default): the display can still sleep, but the Mac won't idle-sleep and stop mining. App Nap is also disabled, so macOS doesn't throttle the miner while its window is hidden.
- The app and its About / Get Info panel now show the real version, and the build is pinned to arm64.

### How It Works:

Every several seconds, the application pretends to watch a particular stream by fetching stream metadata - this is enough to advance the drops. Note that this completely bypasses the need to download any actual stream video and sound. To keep the status (ONLINE or OFFLINE) of the channels up-to-date, there's a websocket connection established that receives events about streams going up or down, or updates regarding the current amount of viewers.

### Features:

- Stream-less drop mining - save on bandwidth.
- Game priority and exclusion lists, allowing you to focus on mining what you want, in the order you want, and ignore what you don't want.
- Sharded websocket connection, allowing for tracking up to `199` channels at the same time.
- Automatic drop campaigns discovery based on linked accounts (requires you to do [account linking](https://www.twitch.tv/drops/campaigns) yourself though).
- Stream tags and drop campaign validation, to ensure you won't end up mining a stream that can't earn you the drop.
- Automatic channel stream switching, when the one you were currently watching goes offline, as well as when a channel streaming a higher priority game goes online.
- Login session is saved in a cookies file, so you don't need to login every time.
- Mining is automatically started as new campaigns appear, and stopped when the last available drops have been mined.

### Usage:

- Download and unzip [the latest release](https://github.com/Binhex-Canada/TwitchDropsMiner-Binhex-Fork/releases/latest), then move the app to your Applications folder.
- Run it and log in to your Twitch account in the Chrome window it opens; the window closes by itself once you're logged in.
- After a successful login, the app should fetch a list of all available campaigns and games you can mine drops for - you can then select and add games of choice to the Priority List available on the Settings tab, and then press on the `Reload` button to start processing. It will fetch a list of all applicable streams it can watch, and start mining right away. You can also manually switch to a different channel as needed.
- If you wish to keep the miner occupied with mining anything it can, beyond what you've selected via the Priority List, you can use the Priority Mode setting to specify the mining order for the rest of the games.
- Make sure to link your Twitch account to game accounts on the [campaigns page](https://www.twitch.tv/drops/campaigns), to enable more games to be mined.

### Pictures:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/inventory-dark.png">
  <img alt="Inventory tab: a campaign with its drops, one claimed and one in progress" src="docs/screenshots/inventory-light.png">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/settings-dark.png">
  <img alt="Settings tab: general options, priority list and exclude list" src="docs/screenshots/settings-light.png">
</picture>

### Notes:

> [!WARNING]  
> Due to how Twitch handles the drop progression on their side, watching a stream in the browser (or by any other means) on the same account that is actively being used by the miner, will usually cause the miner to misbehave, reporting false progress and getting stuck mining the current drop.  
> 
> Using the same account to watch other streams during mining is thus discouraged, in order to avoid any problems arising from it.

> [!CAUTION]  
> Persistent cookies will be stored in the `cookies.jar` file, from which the authorization (login) information will be restored on each subsequent run. Make sure to keep your cookies file safe, as the authorization information it stores can give another person access to your Twitch account, even without them knowing your password!

> [!IMPORTANT]  
> Successfully logging into your Twitch account in the application may cause Twitch to send you a "New Login" notification email. This is normal - you can verify that it comes from your own IP address. The detected browser during the login will be "Chrome", as that's what the miner currently presents itself to the Twitch server.

> [!NOTE]  
> The time remaining timer always countdowns a single minute and then stops - it is then restarted only after the application redetermines the remaining time. This "redetermination" can happen at any time Twitch decides to report on the drop's progress, but not later than 20 seconds after the timer reaches zero. The seconds timer is only an approximation and does not represent nor affect actual mining speed. The time variations are due to Twitch sometimes not reporting drop progress at all, or reporting progress for the wrong drop - these cases have all been accounted for in the application though.

> [!NOTE]  
> The source code requires Python 3.11 or higher to run. The ARM64 build uses Python 3.12.

### Notes about the macOS build:

- The macOS version is packaged using PyInstaller into a standalone `.app` bundle, distributed as a ZIP archive.
- Since this application is not signed with a paid Apple Developer Certificate, **macOS Gatekeeper will block it** on the first run (saying it "The application is damaged and can't be opened").
  - **To fix this**: Either open the Terminal in the folder the app is in (or navigating with `cd path/to/folder`) and enter `xattr -cr "Twitch Drops Miner (by DevilXD).app"` or just type `xattr -cr ` (make sure to put a space at the end), drag and drop the `Twitch Drops Miner (by DevilXD).app` file into the terminal window (this will auto-fill the path) and enter
- Persistent files (like `cookies.jar`, `settings.json`, `lock.file` and the `cache` folder) are stored in `~/Library/Application Support/TwitchDropsMiner` (in Finder, choose Go > Go to Folder and paste that path), so they're kept when the app is replaced with a new version.

### Advanced Usage:

If you'd be interested in running the latest master from source or building your own executable, see the wiki page explaining how to do so: https://github.com/DevilXD/TwitchDropsMiner/wiki/Setting-up-the-environment,-building-and-running

### Support

If you'd encounter any issues with the miner:

- Please see the [troubleshooting page](https://github.com/DevilXD/TwitchDropsMiner/wiki/Troubleshooting) for some common issues and their explanation.  
- Please [search the issues page](https://github.com/DevilXD/TwitchDropsMiner/issues?q=sort%3Aupdated-desc%20is%3Aissue) to see if your issue hasn't been reported yet.  
- If it's not been reported yet, feel free to open a new issue, describing your problem.

If you like the application and found it useful, please consider donating a small amount of money to support me. Thank you!

<div align="center">

[![Buy me a coffee](https://i.imgur.com/cL95gzE.png)](
    https://www.buymeacoffee.com/DevilXD
)
[![Support me on Patreon](https://i.imgur.com/Mdkb9jq.png)](
    https://www.patreon.com/bePatron?u=26937862
)

</div>

### Project goals:

Twitch Drops Miner (TDM for short) has been designed with a couple of simple goals in mind. These are, specifically:

- Twitch Drops oriented - it's in the name. That's what I made it for.
- Easy to use for an average person. Includes a nice looking GUI and is packaged as a ready-to-go executable, without requiring an existing Python installation to work.
- Intended as a helper tool that starts together with your PC, runs in the background through out the day, and then closes together with your PC shutting down at the end of the day. If it can run continuously for 24 hours at minimum, and not run into any errors, I'd call that good enough already.
- Requiring a minimum amount of attention during operation - check it once or twice through out the day to see if everything's fine with it.
- Underlying service friendly - the amount of interactions done with the Twitch site is kept to the minimum required for reliable operation, at a level achievable by a diligent site user.

TDM is not intended for/as:

- Mining channel points - again, it's about the drops: only.
- Mining anything else besides Twitch drops - no, I won't be adding support for a random 3rd party site that also happens to rely on watching Twitch streams.
- Unattended operation: worst case scenario, it'll stop working and you'll hopefully notice that at some point. Hopefully.
- 100% uptime application, due to the underlying nature of it, expect fatal errors to happen every so often.
- Being hosted on a remote server as a 24/7 miner.
- Being used with more than one managed account.
- Mining campaigns the managed account isn't linked to.

This means that features such as:

- It being possible to run it without a GUI, or with only a console attached.
- Any form of automatic restart when an error happens.
- Docker or any other form of remote deployment.
- Using it with more than one managed account.
- Making it possible to mine campaigns that the managed account isn't linked to.
- Anything that increases the site processing load caused by the application.
- Any form of additional notifications system (email, webhook, etc.), beyond what's already implemented.

..., are most likely not going to be a feature, ever. You're welcome to search through the existing issues to comment on your point of view on the relevant matters, where applicable. Otherwise, most of the new issues that go against these goals will be closed and the user will be pointed to this paragraph.

For more context about these goals, please check out these issues: [#161](https://github.com/DevilXD/TwitchDropsMiner/issues/161), [#105](https://github.com/DevilXD/TwitchDropsMiner/issues/105), [#84](https://github.com/DevilXD/TwitchDropsMiner/issues/84)

### Credits:

<!---
Note: The translations credits are sorted alphabetically, based on their English language name.
When adding a new entry, please ensure to insert it in the correct place in the second section.
Non-translations related credits should be added to the first section instead.

Note: When adding a new credits line below, please add two trailing spaces at the end
of the previous line, if they aren't already there. Doing so ensures proper markdown
rendering on Github. In short: Each credits line should end with two trailing spaces,
placed past the period character at the end.

• Last line can have the two trailing spaces omitted.
• Please ensure your editor won't trim the trailing spaces upon saving the file.
• Please ensure to leave a single empty new line at the end of the file.
-->

@guihkx - For the CI script, CI maintenance, and everything related to Linux builds.  
@kWAYTV - For the implementation of the dark mode theme.  
@crocchetto - For the macOS port.  

@Bamboozul - For the entirety of the Arabic (العربية) translation.  
@Suz1e - For the entirety of the Chinese (简体中文) translation and revisions.  
@wwj010, @zhangminghao1989, @Self4215 - For the Chinese (简体中文) translation corrections and revisions.  
@Ricky103403 - For the entirety of the Traditional Chinese (繁體中文) translation.  
@LusTerCsI - For the Traditional Chinese (繁體中文) translation corrections and revisions.  
@nwvh - For the entirety of the Czech (Čeština) translation.  
@Kjerne - For the entirety of the Danish (Dansk) translation.  
@lmdpocus - For the entirety of the Dutch (Nederlandse) translation.  
@Rensoraa - For the Traditional Dutch (Nederlandse) translation corrections and revisions.  
@roobini-gamer - For the entirety of the French (Français) translation.  
@Calvineries - For the French (Français) translation revisions.  
@ThisIsCyreX - For the entirety of the German (Deutsch) translation.  
@Nagyhoho1234 - For the entirety of the Hungarian (Magyar) translation.  
@Eriza-Z - For the entirety of the Indonesian translation.  
@casungo - For the entirety of the Italian (Italiano) translation.  
@ShimadaNanaki - For the entirety of the Japanese (日本語) translation.  
@biroman -  For the entirety of the Norwegian (Norsk) translation.  
@Patriot99 - For the Polish (Polski) translation and revisions (co-authored with @DevilXD).  
@zarigata - For the entirety of the Portuguese (Português) translation.  
@Sergo1217 - For the entirety of the Russian (Русский) translation.  
@kilroy98, @flamesv - For the Russian (Русский) translation corrections and revisions.  
@Shofuu - For the entirety of the Spanish (Español) translation and revisions.  
@Forero-0 - For the Spanish (Español) translation revisions.  
@alikdb - For the entirety of the Turkish (Türkçe) translation.  
@DogancanYr, @Elderly-Emre, @Hweord - For the Turkish (Türkçe) translation corrections and revisions.  
@Nollasko - For the entirety of the Ukrainian (Українська) translation and revisions.  
@kilroy98 - For the Ukrainian (Українська) translation corrections and revisions.  
