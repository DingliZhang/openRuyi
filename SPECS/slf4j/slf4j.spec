# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1

Name:           slf4j
Version:        2.0.20
Release:        %autorelease
Summary:        SLF4J 2 logging API and JUL and Commons Logging bridges
License:        MIT AND Apache-2.0
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:843a728aace3c454e08bb1574c470a06551256e6f0389ced7bc520740d9667e9
Source0:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{version}#/slf4j-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif

%description
The SLF4J 2 API discovers providers through ServiceLoader. Its bridges
forward java.util.logging and Commons Logging messages to SLF4J 2.

%prep
%autosetup -n slf4j-v_%{version}
cp -p jcl-over-slf4j/LICENSE.txt LICENSE-jcl.txt
find . -name '*.jar' -delete
%pom_remove_plugin :central-publishing-maven-plugin
%pom_xpath_remove pom:extensions parent
%pom_remove_plugin :maven-source-plugin parent
%pom_xpath_remove "pom:dependency[pom:scope='test']" parent

%pom_xpath_remove "pom:modules/pom:module[not(.='parent' or .='slf4j-api' or .='slf4j-simple' or .='jul-to-slf4j' or .='jcl-over-slf4j')]"
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" slf4j-api
%pom_xpath_remove -rf "pom:dependency[pom:scope='test']"
%pom_remove_plugin -r :maven-javadoc-plugin
# The installed Maven toolchain resolves the SLF4J 2.0.17 coordinates.
%mvn_compat_version "org.slf4j:*" 2 %{version} 2.0.17

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt LICENSE-jcl.txt

%changelog
%autochangelog
