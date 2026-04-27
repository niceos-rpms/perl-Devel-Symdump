Name:           perl-Devel-Symdump
Epoch:          1
Version:        2.18
Release:        1%{?dist}
BuildArch:      noarch

Summary:        A Perl module for inspecting Perl's symbol table
Summary(ru):    Инспекция таблицы символов Perl

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Devel-Symdump
Source0:        https://cpan.metacpan.org/authors/id/A/AN/ANDK/Devel-Symdump-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

BuildRequires:  perl(B)
BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(constant)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)

BuildRequires:  perl(English)
BuildRequires:  perl(lib)
BuildRequires:  perl(Test::Harness) >= 3.04
BuildRequires:  perl(Test::More)
BuildRequires:  perl(warnings)

Requires:       perl(B)

%description
The perl module Devel::Symdump provides a convenient way to inspect perl's
symbol table and the class hierarchy within a running program.

%description -l ru
Devel::Symdump предоставляет удобный способ инспектировать таблицу символов Perl
и иерархию классов внутри запущенной программы. Это полезно при отладке,
диагностике и разработке инструментов анализа.

%package tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl-Test-Harness

%description -n %{name}-tests
Test suite shipped with %{name}. Run it with "%{_libexecdir}/%{name}/test".
This is split out to keep the main package lightweight.

%description -l ru -n %{name}-tests
Набор тестов из исходников %{name}. Запуск: "%{_libexecdir}/%{name}/test".
Тесты вынесены в отдельный подпакет, чтобы базовая установка оставалась лёгкой.

%prep
%autosetup -n Devel-Symdump-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

# RU: Установка тестов в подпакет tests (без мутаций апстрима).
# EN: Install upstream tests into the tests subpackage (without mutating upstream).
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}

cat > %{buildroot}%{_libexecdir}/%{name}/test << 'EOF'
#!/bin/sh
set -e
cd "$(dirname "$0")"
NPROC="$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
exec prove -I . -j "${NPROC}"
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

%check
%make_build test

%files -f %{name}.files
%doc Changes README

%files tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1:2.18-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
