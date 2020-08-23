Name:           neovim-qt
Version:        0.2.16.1
Release:        1%{?dist}
Summary:        Neovim client library and GUI, in Qt5. 

License:        ISC
URL:            https://github.com/equalsraf/neovim-qt
Source0:        %{url}/archive/v%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtsvg-devel
BuildRequires:  msgpack-devel
BuildRequires:       neovim
Requires:       neovim

%description
Neovim client library and GUI, in Qt5.

%prep
%autosetup

%build

%cmake -Bbuild \
       -DUSE_SYSTEM_MSGPACK:BOOL=ON \
       .

%make_build -C build

%install
%make_install -C build

mkdir %{buildroot}%{_libdir}
install -m 755 build/lib/libneovim-qt-gui.so %{buildroot}%{_libdir}/libneovim-qt-gui.so

%files
%{_bindir}/nvim-qt
%{_libdir}/libneovim-qt-gui.so
%{_datadir}/applications/nvim-qt.desktop
%{_datadir}/icons/hicolor/192x192/apps/nvim-qt.png
%{_datadir}/nvim-qt/runtime/README.md
%{_datadir}/nvim-qt/runtime/doc/nvim_gui_shim.txt
%{_datadir}/nvim-qt/runtime/doc/tags
%{_datadir}/nvim-qt/runtime/plugin/nvim_gui_shim.vim
%license LICENSE

%changelog
* Sun Aug 23 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 0.2.16.1-1
- Initial release


