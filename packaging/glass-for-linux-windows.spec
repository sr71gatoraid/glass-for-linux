Name:           glass-for-linux-windows
Version:        0.2.0
Release:        1%{?dist}
Summary:        Glass window decorations and Qt 6 controls for KDE Plasma
License:        GPL-2.0-or-later
Source0:        glass-window-style.tar.gz
Source1:        glass-for-linux-window-assets.tar.gz
Patch0:         window-style.patch
ExclusiveArch:  x86_64
BuildRequires:  cmake gcc-c++ extra-cmake-modules gettext ninja-build
BuildRequires:  qt6-qtbase-devel qt6-qtdeclarative-devel
BuildRequires:  kdecoration-devel = 6.8.3
BuildRequires:  kf6-kcolorscheme-devel kf6-kconfig-devel kf6-kcoreaddons-devel
BuildRequires:  kf6-frameworkintegration-devel kf6-kguiaddons-devel kf6-ki18n-devel
BuildRequires:  kf6-kiconthemes-devel kf6-kirigami-devel kf6-kcmutils-devel kf6-kwindowsystem-devel
Requires:       glass-for-linux = 0.2.0
Requires:       kwin = 6.8.3

%description
A coordinated Qt Widgets style and KWin window decoration that add
translucent backgrounds and bars, rounded controls, and visible scrollbars.

%prep
%setup -q -n glass-window-style -a 1
%patch -P 0 -p1

%build
%cmake -G Ninja -DBUILD_QT5=OFF -DBUILD_QT6=ON -DWITH_DECORATIONS=ON
%cmake_build

%install
%cmake_install
install -Dm644 project/profiles/windows.json %{buildroot}%{_datadir}/glass-for-linux/windows.json

%files
%license COPYING
%{_bindir}/glass-settings6
%{_libdir}/qt6/plugins/styles/glass6.so
%{_libdir}/qt6/plugins/kstyle_config/glassstyleconfig.so
%{_libdir}/qt6/plugins/org.kde.kdecoration3/org.kde.glass.so
%{_libdir}/qt6/plugins/org.kde.kdecoration3.kcm/kcm_glassdecoration.so
%{_datadir}/applications/glassstyleconfig.desktop
%{_datadir}/applications/kcm_glassdecoration.desktop
%{_datadir}/color-schemes/Glass*.colors
%{_datadir}/icons/hicolor/scalable/apps/glass-settings.svgz
%{_datadir}/kstyle/themes/glass.themerc
%{_datadir}/kservices6/glassdecorationconfig.desktop
%{_datadir}/glass-for-linux/windows.json
%exclude %{_libdir}/cmake/Glass/

%changelog
* Sat Nov 28 2026 Glass for Linux contributors - 0.2.0-1
- Package the Qt 6 style and refraction-aware KWin title bars.
