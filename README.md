# iTunes Claim Helper
A lightweight Windows utility that helps you claim iOS apps to your iCloud/Apple ID using iTunes 12.6.5.3. Paste an App Store link or app ID, and it opens the corresponding `itms://` link in iTunes — claiming the app so your older device's App Store can offer you the latest iOS-compatible version instead of forcing an unsupported update.

## What this is for

Some apps on the App Store have been updated to require a newer version of iOS than your device can run. However, Apple usually keeps older, compatible builds of an app available — **if the app is claimed to your Apple ID first.**

This tool automates that claiming step:

1. You paste an App Store link (or just the app ID) into the tool.
2. It opens the corresponding `itms://` link using **iTunes 12.6.5.3**.
3. Opening the app's page in iTunes this way and clicking Install claims it to your iCloud/Apple ID (also downloading an IPA to your PC which you can safely delete) — even if you don't install it through iTunes itself.
4. Afterward, go to the **App Store app on your actual device**, search for the app, and tap Install/Get. Since it's now claimed to your account, the App Store will offer to install the **latest version compatible with your device's iOS version**, instead of forcing the newest release.

This is purely for the *claiming* step — installation always happens through the App Store on your device, not through iTunes.

## Requirements

- **Windows** (the `.exe` build targets Windows; the Python script itself is cross-platform)
- **iTunes 12.6.5.3** installed and set as the default handler for `itms://` links
  - This specific older version is required because newer iTunes releases removed the classic App Store browsing/download interface.
  - Recommended: disable iTunes auto-update in its preferences, so it doesn't silently update itself to a newer version and break this behavior.
  - Download (64-bit): `https://tinyurl.com/yckernyf`
  - Download (32-bit): `https://tinyurl.com/munxjvr3`
- **Python 3** (only needed if you want to run the script directly or rebuild the `.exe` yourself)
  - Download: `https://www.python.org/ftp/python/3.14.6/python-3.14.6-amd64.exe`

## Using the app

1. Launch `iTunesClaimHelper.exe` (or run `open_itunes_app.py` with Python).
2. In the **App ID or link** field, paste either:
   - A full App Store link, e.g. `https://apps.apple.com/us/app/some-app-name/id284882215`
   - An iTunes link, e.g. `https://itunes.apple.com/app/id284882215`
   - Just the app ID, e.g. `id284882215` or `284882215`
3. Click **Open App** (or press Enter).
4. iTunes 12.6.5.3 will open to that app's page where you click Install, claiming it to your Apple ID.
5. On your older device, open the **App Store**, search for the app, and tap Install — you'll be offered the latest version compatible with your device.

## Running from source

If you have Python installed:

```
python open_itunes_app.py
```

## Building your own .exe

If you'd rather build the executable yourself instead of using a prebuilt one:

### 1. Install Python

Download from [python.org](https://www.python.org/downloads/) (recommended over the Microsoft Store version, which sometimes has issues with `pip`). During setup, check the box **"Add python.exe to PATH"**.

### 2. Verify the install

Open Command Prompt and run:

```
python --version
```

### 3. Install PyInstaller

```
pip install pyinstaller
```

If `pip` isn't recognized (common with the Microsoft Store version of Python), use:

```
python -m pip install pyinstaller
```

### 4. Build the executable

From the folder containing `open_itunes_app.py`:

```
pyinstaller --onefile --windowed --name "iTunesClaimHelper" open_itunes_app.py
```

If `pyinstaller` isn't recognized, use:

```
python -m PyInstaller --onefile --windowed --name "iTunesClaimHelper" open_itunes_app.py
```

### 5. Find your executable

The finished file will be at:

```
dist\iTunesClaimHelper.exe
```

This single file is portable — you can copy or share it without needing Python installed on the target machine, and without keeping the `.py` script alongside it.

Optional: add `--icon=youricon.ico` to the build command to set a custom app icon.

### Cleanup (optional)

After building, PyInstaller leaves behind a `build\` folder and a `.spec` file. These aren't needed once you have your `.exe` — only `dist\iTunesClaimHelper.exe` matters.

## Notes & troubleshooting

- If nothing happens when you click **Open App**, make sure iTunes 12.6.5.3 is installed and registered as the handler for `itms://` links.
- If the app doesn't appear in iTunes at all, it likely means Apple has fully delisted it — in that case, no version (old or new) is obtainable through this method.
- Generally, the app must still be listed as compatible for the App Store to offer an older build — results can vary app to app.

## Credits

- Original HTML/link concept by **Far_Influence_2419**
