Name:           neovim-qt
Version:        0.2.16.1
Release:        0%{?dist}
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
%cmake -DUSE_SYSTEM_MSGPACK:BOOL=ON \
       .
%cmake_build

%install
%cmake_install

%files
%{_bindir}/nvim-qt
%{_datadir}/applications/nvim-qt.desktop
%{_datadir}/icons/hicolor/192x192/apps/nvim-qt.png
%{_datadir}/nvim-qt/runtime/README.md
%{_datadir}/nvim-qt/runtime/doc/nvim_gui_shim.txt
%{_datadir}/nvim-qt/runtime/doc/tags
%{_datadir}/nvim-qt/runtime/plugin/nvim_gui_shim.vim
%license LICENSE

%changelog

