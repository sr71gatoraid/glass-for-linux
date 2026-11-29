# Glass for Linux

Live backdrop refraction for the Plasma panel and, optionally, the launcher and other Plasma applet popups. The effect follows the declared shape of each floating surface to keep the glass fill and refraction aligned. The desktop's existing widget layout stays in place.

## Compatibility

| Platform | Status |
|---|---|
| Fedora 45 x86_64, KWin 6.8.3, Plasma Wayland with OpenGL | First release target |
| Other KWin versions, GNOME Shell, Hyprland, X11 | No release build yet |

The shared profile in `profiles/default.json` defines the panel and popup tint and the KWin parameters. Additional desktop integrations can map the same design to their available backdrop capabilities.

## Install and try it

Install the matching binary RPM, then run the profile tool as your normal desktop user.

```sh
sudo dnf install ./dist/glass-for-linux-0.1.0-2.fc45.x86_64.rpm
glass-for-linux apply --popups
glass-for-linux status
```

Open the application launcher and a tray popup with a detailed window or wallpaper behind them. Move a window just behind the taskbar to see the refraction in motion. Run `glass-for-linux apply` for the panel-only preset. Plasma may disappear briefly while the shell reloads.

## Restore or uninstall

```sh
glass-for-linux restore
sudo dnf remove glass-for-linux
```

The first apply saves the previous theme, panel opacity, and managed KWin keys. Restore uses that snapshot and also restores the previously loaded blur effect. Restore before removing the RPM.

## Build from source

On Fedora 45 with KWin 6.8.3 available, install build requirements and run the build script.

```sh
sudo dnf builddep packaging/glass-for-linux.spec
./packaging/build-fedora.sh
```

The script verifies the pinned KWin Glass commit and builds a binary RPM and a source RPM. The binary requires the matching KWin version because effects use the compositor's native plugin ABI. Check [NOTICE.md](NOTICE.md) for upstream sources and licensing.
