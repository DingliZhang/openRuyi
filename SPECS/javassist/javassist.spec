# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag rel_3_33_0_ga

%bcond bootstrap 1

Name:           javassist
Version:        3.33.0
Release:        %autorelease
Summary:        Java bytecode manipulation library
License:        MPL-1.1 OR LGPL-2.1-or-later OR Apache-2.0
URL:            https://www.javassist.org/
VCS:            git:https://github.com/jboss-javassist/javassist.git
#!RemoteAsset:  sha256:7a89cadb3334c797845452ff155e8dff95f48b2a69d8e8c7608f4aad03a249a1
Source0:        https://codeload.github.com/jboss-javassist/javassist/tar.gz/refs/tags/%{tag}#/%{name}-%{version}.tar.gz
BuildArch:      noarch


# The compiler plugin needs JavaParser before Maven can build itself.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
%endif

%description
Javassist provides source-level and bytecode-level APIs for creating and
modifying Java classes. It can transform class files at load time.

%prep
%autosetup -n javassist-%{tag}
find . -type f \( -name '*.jar' -o -name '*.class' \) -delete
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-enforcer-plugin

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%doc README.md Changes.md
%license License.html

%changelog
%autochangelog
