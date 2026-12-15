# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1

Name:           slf4j2
Version:        2.0.17
Release:        %autorelease
Summary:        SLF4J 2 logging API and JUL and Commons Logging bridges
License:        MIT AND Apache-2.0
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:5df6cd5ba67fe4d874e6b6a10b67431efc8c56442a4dfda0a4c814fe007cc2a9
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
%pom_xpath_remove pom:extensions parent
%pom_remove_plugin :maven-source-plugin parent
%pom_xpath_remove "pom:dependency[pom:scope='test']" parent

%pom_xpath_remove "pom:modules/pom:module[not(.='parent' or .='slf4j-api' or .='slf4j-simple' or .='jul-to-slf4j' or .='jcl-over-slf4j')]"
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" slf4j-api
%pom_xpath_remove -rf "pom:dependency[pom:scope='test']"
%pom_remove_plugin -r :maven-javadoc-plugin
%mvn_compat_version "org.slf4j:*" 2 %{version}
# The Maven launcher loads these bridges from the shared SLF4J directory.
for module in slf4j-api slf4j-simple jul-to-slf4j jcl-over-slf4j; do
    %mvn_file ":$module" "slf4j/$module"
done

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt LICENSE-jcl.txt

%changelog
%autochangelog
