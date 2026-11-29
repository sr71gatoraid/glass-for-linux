# Piss Caca glass bl edition

Live backdrop refraction for the Plasma panel, with optional glass surfaces for Plasma popups, desktop widgets, and native apps. The compositor effect follows the shape each surface declares.

## Compatibility

| Platform | Status |
|---|---|
| Fedora 45 x86_64, KWin 6.8.3, Plasma Wayland with OpenGL | First release target |
| Other KWin versions, GNOME Shell, Hyprland, X11 | No release build yet |

The shared profile in `profiles/default.json` defines the panel and popup tint and the KWin parameters. Additional desktop integrations can map the same design to their available backdrop capabilities.

## Install and try it

Install the matching binary RPM, then run the profile tool as your normal desktop user. The RPM names and the original `glass-for-linux` command are retained for existing installations.

```sh
sudo dnf install ./dist/glass-for-linux-0.2.0-6.fc45.x86_64.rpm
piss-caca-glass-bl-edition apply --popups
piss-caca-glass-bl-edition status
```

Open the application launcher and a tray popup with a detailed window or wallpaper behind them. Move a window just behind the taskbar to see the refraction in motion. Run `piss-caca-glass-bl-edition apply` for the panel-only preset. Plasma may disappear briefly while the shell reloads.

## Optional Qt window styling

Install the window companion RPM alongside the base package, then apply it as your desktop user.

```sh
sudo dnf install ./dist/glass-for-linux-windows-0.2.0-9.fc45.x86_64.rpm
piss-caca-glass-bl-edition windows apply
```

The companion applies a continuous glass surface to the selected Fedora KDE apps. Floating Qt 6 main windows and dialogs use the native widget styling. Native dropdowns, context menus, and submenus use a more translucent gradient over their own rounded backdrop. Plasma's native menus use the same finish. Toolbars, dock and status bars, tab frames, and standard list, tree, and table panes use the window's shared backdrop. Dolphin also styles its standalone path and search bars, Places sidebar, and folder viewports, including split views. The existing Breeze controls retain their drawing and layout. Reopen applications that cache their style.

Editors, terminal text, media canvases, and app-defined content palettes keep their own backgrounds so text and media retain their contrast. Qt Quick applications can pick up the style on controls that use the KDE desktop style bridge. Qt Quick scenes, Qt 5, Electron, and sandboxed applications can draw their own interiors. Window decorations use standard Breeze. The compositor applies translucency to the title bar along with the rest of the selected window.

Use `piss-caca-glass-bl-edition windows restore` to restore only the window settings.

The window profile applies 82% opacity to regular windows and dialogs of selected KDE apps such as Dolphin, Krusader, Konsole, Ark, Discover, and System Settings, including maximized windows. Firefox, Claude, and apps outside the list keep their own opacity. KWin filters the focused app's backdrop across the whole body. Unfocused windows retain transparency with ordinary compositing. The opacity multiplier also affects foreground content drawn by an application. Exclusive fullscreen windows keep their app opacity and stay eligible for direct scanout. The panel and Plasma applet popups can still refract independently. Window frames and contents share the filter when their strengths match, and full-screen windows skip the backdrop. Refraction still adds GPU work relative to a stock opaque window. To enable independent live backdrops on background windows, set `ActiveWindowBackdropOnly=false` in `[Effect-glass-for-linux]` in `kwinrc` and reapply the preset.

After upgrading, rerun `piss-caca-glass-bl-edition apply --popups` and `piss-caca-glass-bl-edition windows apply` to activate the updated compositor and window profile. Your restore point carries forward. To adjust the application opacity after applying the preset, set `ApplicationWindowOpacity` in `[Effect-glass-for-linux]` in `kwinrc` to 70–100 and reconfigure KWin. A value of 100 restores the selected apps’ original opacity and backdrop declarations. To include a compatible app, copy `/usr/share/glass-for-linux/native-apps.list` to `~/.local/share/glass-for-linux/native-apps.list`, add its exact application ID, and reconfigure KWin. Reopen the app for its Qt style to update.

## GTK 3 and GTK 4

The GTK overlay is a separate desktop-wide option. With the companion RPM installed, run `piss-caca-glass-bl-edition gtk apply` and reopen GTK apps. The overlay adds a palette-aware sheen to standard title bars, toolbars, sidebars, window bodies, and menus. It uses GTK's own rendering. Live compositor refraction depends on a client declaring a backdrop region. `piss-caca-glass-bl-edition gtk restore` removes the overlay import from your GTK stylesheets.

## Restore or uninstall

```sh
piss-caca-glass-bl-edition restore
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
