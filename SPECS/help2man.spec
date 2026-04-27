%bcond_with     bootstrap
%bcond_without  man

Name:           help2man
Version:        1.49.3
Release:        1%{?dist}
Summary:        Convert man pages from command-line output
Summary(ru):    Преобразование справочных страниц из вывода командной строки

License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/help2man
Source0:        https://mirror.easyname.at/gnu/help2man/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  gcc
%if %{with bootstrap}
BuildRequires:  make
BuildRequires:  perl
%endif

%description
help2man generates manual pages from a program's --help and --version output.
It is a convenient tool for developers to automatically produce man-page
documentation from existing command help texts.

%description -l ru
help2man создаёт man-страницы для программ на основе вывода их опций --help и
--version. Это удобный инструмент для разработчиков, позволяющий автоматически
генерировать документацию в формате man из уже существующих справочных сообщений.

%prep
%autosetup -n %{name}-%{version}

%build
%configure
%make_build %{?_smp_mflags}

%install
%make_install %{?_smp_mflags}

%files
%doc README NEWS THANKS
%license COPYING
%{_bindir}/help2man
%exclude %{_infodir}/*
%{_mandir}/man1/*
%if %{with man}
%{_libdir}/help2man/bindtextdomain.so
%{_mandir}/*/man1/help2man.1.gz
%{_datadir}/locale/*/LC_MESSAGES/help2man.mo
%endif

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.49.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
