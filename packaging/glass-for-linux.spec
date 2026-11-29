Name:           glass-for-linux
Version:        0.2.0
Release:        6%{?dist}
Summary:        Piss Caca glass bl edition - Live glass refraction for KDE Plasma panels and applet popups
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
Source0:        kwin-glass.tar.gz
Source1:        glass-for-linux-assets.tar.gz
Patch0:         kwin-glass.patch
URL:            https://github.com/sr71gatoraid/piss-caca-glass-bl-edition
ExclusiveArch:  x86_64
BuildRequires:  cmake gcc-c++ extra-cmake-modules gettext ninja-build
BuildRequires:  qt6-qtbase-devel kwin-devel = 6.8.3
BuildRequires:  libepoxy-devel libdrm-devel vulkan-loader-devel
BuildRequires:  kf6-ki18n-devel kf6-kguiaddons-devel kf6-kcmutils-devel
BuildRequires:  kdecoration-devel libplasma-devel python3
Requires:       kwin = 6.8.3
Requires:       plasma-workspace kf6-kconfig systemd

%description
Plasma panel styling and compositor-driven backdrop refraction, with an
optional applet-popup profile and per-user restoration of previous settings.

%prep
%setup -q -n kwin-glass -a 1
%patch -P 0 -p1
install -m644 project/common/nativeglassapps.h src/nativeglassapps.h

%build
%cmake -G Ninja -DGLASS_X11=OFF -DGLASS_WAYLAND=ON
%cmake_build

%install
%cmake_install
mv %{buildroot}%{_datadir}/locale/fr/LC_MESSAGES/kwin_effects_glass.mo %{buildroot}%{_datadir}/locale/fr/LC_MESSAGES/glass_for_linux.mo
install -Dm755 project/tool/piss-caca-glass-bl-edition %{buildroot}%{_bindir}/piss-caca-glass-bl-edition
ln -s piss-caca-glass-bl-edition %{buildroot}%{_bindir}/glass-for-linux
install -Dm644 project/profiles/native-apps.list %{buildroot}%{_datadir}/glass-for-linux/native-apps.list
install -Dm644 project/profiles/default.json %{buildroot}%{_datadir}/glass-for-linux/default.json
python3 project/tool/render-themes.py project %{buildroot}%{_datadir}/plasma/desktoptheme
%find_lang glass_for_linux

%files -f glass_for_linux.lang
%license LICENSE project/COPYING project/packaging/LICENSE-Breeze
%doc project/README.md project/NOTICE.md
%{_bindir}/glass-for-linux
%{_bindir}/piss-caca-glass-bl-edition
%{_libdir}/qt6/plugins/kwin/effects/plugins/glass_for_linux_v4.so
%{_libdir}/qt6/plugins/kwin/effects/configs/glass_for_linux_config.so
%dir %{_datadir}/glass-for-linux
%{_datadir}/glass-for-linux/default.json
%{_datadir}/glass-for-linux/native-apps.list
%{_datadir}/plasma/desktoptheme/glass-for-linux/
%{_datadir}/plasma/desktoptheme/glass-for-linux-popups/

%changelog
* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-6
- Restrict application glass to an explicit native-application list.

* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-5
- Add compositor translucency and focused window backdrops for opaque clients.

* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-4
- Rename the project and provide the new command with a compatibility alias.

* Sun Nov 29 2026 Glass for Linux contributors - 0.2.0-3
- Add desktop widget surfaces and manage optional GTK styling.

* Sun Nov 29 2026 Glass for Linux contributors - 0.2.0-2
- Bound live backdrop filtering and reuse matching window frame and body passes.

* Sat Nov 28 2026 Glass for Linux contributors - 0.2.0-1
- Add optional restoration and activation of the Qt window style.

* Sat Nov 28 2026 Glass for Linux contributors - 0.1.0-2
- Avoid unnecessary Plasma restarts and recover from the shell start limit.

* Sat Nov 28 2026 Glass for Linux contributors - 0.1.0-1
- Initial Fedora release with panel refraction and optional applet popup refraction.
