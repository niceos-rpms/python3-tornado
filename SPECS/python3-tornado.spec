Name:           python3-tornado
Version:        6.5.2
Release:        1%{?dist}
Summary:        Tornado web framework for Python 3
Summary(ru):    Веб-фреймворк Tornado для Python 3
License:        Apache-2.0
URL:            https://pypi.python.org/pypi/tornado

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://files.pythonhosted.org/packages/09/ce/1eb500eae19f4648281bb2186927bb062d2438c2e5093d1360391afd2f90/tornado-6.5.2.tar.gz

BuildRequires:  python3
BuildRequires:  python3-devel
BuildRequires:  python3-libs
BuildRequires:  python3-setuptools

Requires:       python3
Requires:       python3-libs

%description
Tornado is a Python web framework and asynchronous networking library. It is designed for building
scalable, high-performance web applications and supports WebSockets, templates, and non-blocking I/O.

%description -l ru
Tornado — веб-фреймворк и асинхронная сетевая библиотека на Python. Он предназначен для создания
масштабируемых и высокопроизводительных веб-приложений и поддерживает WebSocket, шаблоны и неблокирующий ввод/вывод.

%prep
%autosetup -n tornado-%{version}

%build
%py3_build

%install
%py3_install

%files
%defattr(-,root,root,-)
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 6.5.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
