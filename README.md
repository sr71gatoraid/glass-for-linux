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
sudo dnf install ./dist/glass-for-linux-0.2.0-1.fc45.x86_64.rpm
glass-for-linux apply --popups
glass-for-linux status
```

Open the application launcher and a tray popup with a detailed window or wallpaper behind them. Move a window just behind the taskbar to see the refraction in motion. Run `glass-for-linux apply` for the panel-only preset. Plasma may disappear briefly while the shell reloads.

## Optional Qt window styling

Install the window companion RPM alongside the base package, then apply it as your desktop user.

```sh
sudo dnf install ./dist/glass-for-linux-windows-0.2.0-4.fc45.x86_64.rpm
glass-for-linux windows apply
```

The companion adds a KWin title-bar decoration and a native Qt 6 Widgets style. Floating title bars declare a refraction region and share a tint with the top of the client area. One continuous window backdrop spans the menu bar, toolbars, and body. Buttons, inputs, scrollbars, and window controls retain the original Breeze drawing and layout. Docked Qt toolbars get a soft sheen. Dolphin also styles its standalone path and search bars, Places sidebar, and folder viewports, including split views. Konsole retains its profile colors in the terminal area. Reopen applications that cache their style. GTK, Electron, and sandboxed apps use their own widget styles.

Use `glass-for-linux windows restore` to restore only the window settings.

## Restore or uninstall

```sh
glass-for-linux restore
sudo dnf remove glass-for-linux glass-for-linux-windows
```

The first apply saves the previous theme, panel opacity, and managed KWin keys. Restore uses that snapshot and also restores the previously loaded blur effect. Restore before removing the RPM.

## Build from source

On Fedora 45 with KWin 6.8.3 available, install build requirements and run the build script.

```sh
sudo dnf builddep packaging/glass-for-linux.spec
./packaging/build-fedora.sh
sudo dnf builddep packaging/glass-for-linux-windows.spec
./packaging/build-fedora.sh windows
```

The script verifies the pinned KWin Glass commit and builds a binary RPM and a source RPM. The binary requires the matching KWin version because effects use the compositor's native plugin ABI. Check [NOTICE.md](NOTICE.md) for upstream sources and licensing.
