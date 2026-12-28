# Prism 26.4.1

Minecraft 26.4.1 with Fabric Loader 0.20.1, based on Fabulously Optimized 16.1.0-alpha.3. The pack preserves the installed mod versions, resource packs, keybinds, video options, and mod settings.

## Install in Prism Launcher

1. Download [prism-26.4.1.mrpack](https://github.com/cxnmai/prism-26.4.1/releases/latest/download/prism-26.4.1.mrpack).
2. In Prism Launcher, choose **Add Instance → Import** and select the downloaded file.
3. Sign in to Microsoft and launch the new instance. Prism downloads the 47 mods and three resource packs from Modrinth during import. Mod Menu Helper is included in the pack.

The import creates fresh Prism launcher settings. The repository also keeps a portable copy of the original `instance.cfg` and `mmc-pack.json` for reference. Java and the audio output device can be selected on the destination computer. This public snapshot excludes accounts, the multiplayer server list, and machine-specific paths.

## Build from Git

Run `python3 build-pack.py` from a checkout to rebuild `prism-26.4.1.mrpack`. The download manifest pins exact versions and the `minecraft/` folder contains the files that Prism copies into the instance on import.

[Mod Menu Helper license](licenses/ModMenuHelper.txt)
