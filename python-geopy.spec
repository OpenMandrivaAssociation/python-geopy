Name:		python-geopy
Version:	2.5.0
Release:	1
Summary:	Python Geocoding Toolbox
License:	MIT
Group:		Development/Python
URL:		https://github.com/geopy/geopy
Source0:	geopy-2.5.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Python Geocoding Toolbox.

%prep
%setup -q -n geopy-2.5.0

%files
%license LICENSE
%doc README.rst
%{python_sitelib}/geopy
%{python_sitelib}/geopy-2.5.0.dist-info
