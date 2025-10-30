Name:           neovim-qt
Version:        0.2.19
Release:        1%{?dist}
Summary:        Neovim client library and GUI, in Qt5.

License:        ISC
URL:            https://github.com/equalsraf/neovim-qt
Source0:        %{url}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtsvg-devel
BuildRequires:  msgpack-devel
BuildRequires:  neovim
Requires:       neovim

%description
Neovim client library and GUI, in Qt5.

%prep
%autosetup

%build

%cmake -DUSE_SYSTEM_MSGPACK:BOOL=ON
%cmake_build

%install
%cmake_install

mkdir %{buildroot}%{_libdir}
#install -m 755 build/lib/libneovim-qt-gui.so %{buildroot}%{_libdir}/libneovim-qt-gui.so

%files
%{_bindir}/nvim-qt
%{_datadir}/applications/nvim-qt.desktop
%{_datadir}/icons/hicolor/192x192/apps/nvim-qt.png
%{_datadir}/icons/hicolor/scalable/apps/nvim-qt.svg
%dir %{_datadir}/nvim-qt/
%{_datadir}/nvim-qt/LICENSE
%{_datadir}/nvim-qt/runtime/doc/nvim_gui_shim.txt
%{_datadir}/nvim-qt/runtime/doc/tags
%{_datadir}/nvim-qt/runtime/plugin/nvim_gui_shim.vim
%license LICENSE

%changelog
* Thu Oct 30 2025 Jan200101 <sentrycraft123@gmail.com> - 0.2.19-1
- Update to 0.2.19

* Sat Oct 28 2023 Jan Drögehoff <sentrycraft123@gmail.com> - 0.2.18-1
- Update to 0.2.18

* Wed Apr 19 2023 Jan Drögehoff <sentrycraft123@gmail.com> - 0.2.17-1
- Update to 0.2.17

* Sat Mar 26 2022 Jan Drögehoff <sentrycraft123@gmail.com> - 0.2.16.1-2
- move to out of tree builds

* Sun Aug 23 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 0.2.16.1-1
- Initial release


