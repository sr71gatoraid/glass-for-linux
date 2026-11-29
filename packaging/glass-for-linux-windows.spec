Name:           glass-for-linux-windows
Version:        0.2.0
Release:        9%{?dist}
Summary:        Piss Caca glass bl edition - Breeze controls with glass backgrounds for KDE Plasma
License:        GPL-2.0-only AND (GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL) AND MIT
Source0:        breeze-glass.tar.gz
Source1:        glass-for-linux-window-assets.tar.gz
Patch0:         window-style.patch
URL:            https://github.com/sr71gatoraid/piss-caca-glass-bl-edition
ExclusiveArch:  x86_64
BuildRequires:  cmake gcc-c++ extra-cmake-modules gettext ninja-build
BuildRequires:  qt6-qtbase-devel qt6-qtdeclarative-devel qt6-qtsvg-devel
BuildRequires:  kdecoration-devel = 6.8.3
BuildRequires:  kf6-kcolorscheme-devel kf6-kconfig-devel kf6-kconfigwidgets-devel kf6-kcoreaddons-devel
BuildRequires:  kf6-frameworkintegration-devel kf6-kguiaddons-devel kf6-ki18n-devel
BuildRequires:  kf6-kiconthemes-devel kf6-kcmutils-devel kf6-kwindowsystem-devel
Requires:       glass-for-linux = 0.2.0
Requires:       kwin = 6.8.3
Requires:       plasma-breeze = 6.8.3
Requires:       plasma-breeze-qt6 = 6.8.3

%description
Breeze window and Qt Widgets styles with coordinated translucent backgrounds.
Buttons, scrollbars and other interactive controls use Breeze's original code.

%prep
%setup -q -n breeze-glass -a 1
%patch -P 0 -p1
install -m644 project/common/nativeglassapps.h kstyle/nativeglassapps.h

%build
%cmake -G Ninja -DBUILD_QT5=OFF -DBUILD_QT6=ON -DBUILD_CURSOR=OFF -DWITH_WALLPAPERS=OFF -DBUILD_TESTING=OFF -DWITH_DECORATIONS=ON
%cmake_build --target breeze6 breezedecoration

%install
install -Dm755 %{_vpath_builddir}/bin/breezeglass6.so %{buildroot}%{_libdir}/qt6/plugins/styles/breezeglass6.so
install -Dm755 %{_vpath_builddir}/bin/org.kde.breeze.glass.so %{buildroot}%{_libdir}/qt6/plugins/org.kde.kdecoration3/org.kde.breeze.glass.so
install -Dm644 project/packaging/breeze-glass.themerc %{buildroot}%{_datadir}/kstyle/themes/breeze-glass.themerc
install -Dm644 project/profiles/windows.json %{buildroot}%{_datadir}/glass-for-linux/windows.json
install -Dm644 -t %{buildroot}%{_datadir}/glass-for-linux/gtk project/theme/gtk/gtk-*.css

%files
%license LICENSES/GPL-2.0-only.txt LICENSES/GPL-2.0-or-later.txt LICENSES/GPL-3.0-only.txt LICENSES/LicenseRef-KDE-Accepted-GPL.txt LICENSES/MIT.txt
%{_libdir}/qt6/plugins/styles/breezeglass6.so
%{_libdir}/qt6/plugins/org.kde.kdecoration3/org.kde.breeze.glass.so
%{_datadir}/kstyle/themes/breeze-glass.themerc
%{_datadir}/glass-for-linux/windows.json
%{_datadir}/glass-for-linux/gtk/

%changelog
* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-9
- Strengthen the glass finish on native menus and dropdowns.

* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-8
- Keep standard Breeze decorations and scope Qt glass to native utilities.

* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-7
- Apply 82 percent window opacity through the desktop profile.

* Sun Nov 29 2026 Piss Caca glass bl edition contributors - 0.2.0-6
- Present the new project name in the window decoration.

* Sun Nov 29 2026 Glass for Linux contributors - 0.2.0-5
- Style Qt menus, dropdowns, dialogs and shared panes. Add optional GTK surfaces.

* Sun Nov 29 2026 Glass for Linux contributors - 0.2.0-4
- Add integrated toolbar, Dolphin navigation, Places, and file-list surfaces.

* Sat Nov 28 2026 Glass for Linux contributors - 0.2.0-3
- Match the blur strength on both sides of the title-bar join.

* Sat Nov 28 2026 Glass for Linux contributors - 0.2.0-2
- Restore native Breeze controls and align the title bar, toolbars, and window background.

* Sat Nov 28 2026 Glass for Linux contributors - 0.2.0-1
- Package the Qt 6 style and refraction-aware KWin title bars.
