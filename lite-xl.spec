%global         realname lite

Name:           %{realname}-xl
Version:        1.16.12
Release:        1%{?dist}
Summary:        A lightweight text editor written in Lua

License:        MIT
URL:            https://github.com/franko/lite-xl
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{realname}.desktop
Source2:        %{realname}16.png
Source3:        %{realname}32.png
Source4:        %{realname}48.png
Source5:        %{realname}64.png
# lite-xl depends on lua5.2
# this tries adding support for lua5.4
Patch0:         0001-add-support-for-lua5.4.patch
Patch1:         0001-documents-should-not-be-put-into-global-doc-root.patch

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  libX11-devel
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(lua)
BuildRequires:  pkgconfig(libagg)
BuildRequires:  desktop-file-utils
# bit32 was only present in Lua 5.2 and we need it
Requires:       lua-bit32
Requires:       hicolor-icon-theme

Conflicts:      %{realname}

%description
lite is a lightweight text editor written mostly in Lua
it aims to provide something practical, pretty, small
and fast, implemented as simply as possible; easy to
modify and extend, or to use without doing either.

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

mkdir -p %{buildroot}%{_datadir}/icons/hicolor/{16x16,32x32,48x48,64x64,scalable}/apps
install -p icon.ico %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{realname}.ico
install -p %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/%{realname}.png
install -p %{SOURCE3} %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/%{realname}.png
install -p %{SOURCE4} %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/%{realname}.png
install -p %{SOURCE5} %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/%{realname}.png

desktop-file-install \
    --set-name='Lite XL' \
    --dir=%{buildroot}/%{_datadir}/applications \
    %{SOURCE1}

%files
%{_bindir}/%{realname}
%{_datadir}/%{name}/
%{_datadir}/applications/%{realname}.desktop
%{_datadir}/icons/hicolor/*/apps/%{realname}.png
%{_datadir}/icons/hicolor/scalable/apps/%{realname}.ico
%{_docdir}/%{name}/contributors.md
%{_docdir}/%{name}/default-keymap.md
%{_docdir}/%{name}/licenses.md
%{_docdir}/%{name}/usage.md

%license LICENSE

%changelog
* Tue Jun 22 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 1.16.12-1
- Update to 1.16.12

* Fri Jun 11 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 1.16.11-1
- Update to 1.16.11

* Thu May 13 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 1.16.9-3
- fix project search

* Sat May 08 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 1.16.9-2
- Add desktop file, update patch for bit32

* Sat May 08 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 1.16.9-1
- Initial spec


