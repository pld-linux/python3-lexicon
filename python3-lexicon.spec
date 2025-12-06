#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_without	tests	# unit tests

Summary:	Powerful dict subclass(es) with aliasing & attribute access
Summary(pl.UTF-8):	Funkcjonalne podklasy dict z dostępem przez aliasy i atrybuty
Name:		python3-lexicon
Version:	3.0.0
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/lexicon/
Source0:	https://files.pythonhosted.org/packages/source/l/lexicon/lexicon-%{version}.tar.gz
# Source0-md5:	04ebce994b66b0eaff6bca6eb80466c8
URL:		https://pypi.org/project/lexicon/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-setuptools >= 1:77
%if %{with tests}
BuildRequires:	python3-pytest
BuildRequires:	python3-pytest-relaxed >= 2
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-releases >= 2.1
BuildRequires:	sphinx-pdg-3 >= 5.3
%endif
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Lexicon is a simple collection of dict subclasses providing extra
power:
- AliasDict: a dictionary supporting both simple and complex key
  aliasing:
  - Alias a single key to another key, for both reads and writes.
  - Alias a single key to a list of other keys, for writing only.
  - Aliasing is recursive: an alias pointing to another alias will
    behave as if it points to the other alias' target.
- AttributeDict: supporting attribute read & write access.
- Lexicon: a subclass of both of the above which exhibits both sets of
  behavior.

%description -l pl.UTF-8
Lexicon to zgodny z Pythonem 2.6+ i 3.3+ zbiór prostych podklas dict,
zapewniających dodatkowe funkcje:
- AliasDict - słownik obsługujący proste i bardziej złożone aliasy
  kluczy:
  - alias pojedynczego klucza pod innym przy odczycie i zapisie
  - alias wielu kluczy pod jednym, tylko do zapisu
  - aliasy są rekurencyjne: alias wskazujący na alias zachowuje się
    tak, jakby wskazywał na cel tego aliasu
- AttributeDict - obsługujący odczyt i zapis poprzez atrybuty
- Lexicon - podklasy obu, udostępniające oba zachowania.

%package apidocs
Summary:	API documentation for Python lexicon module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona lexicon
Group:		Documentation

%description apidocs
API documentation for Python lexicon module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona lexicon.

%prep
%setup -q -n lexicon-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_relaxed.plugin \
%{__python3} -m pytest tests
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
sphinx-build-3 -b html docs docs/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.rst
%{py3_sitescriptdir}/lexicon
%{py3_sitescriptdir}/lexicon-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_static,*.html,*.js}
%endif
