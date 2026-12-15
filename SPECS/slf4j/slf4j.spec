# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global slf4j1_version 1.7.36
%global slf4j2_version 2.0.17

Name:           slf4j
Version:        %{slf4j1_version}
Release:        %autorelease
Summary:        Logging facade and bridges for Java
License:        MIT AND Apache-2.0
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:a2deaffa191c81abbf830d4060eb84129f31b9b3b945b7791344e8875b595286
Source0:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{slf4j1_version}#/slf4j-%{slf4j1_version}.tar.gz
#!RemoteAsset:  sha256:5df6cd5ba67fe4d874e6b6a10b67431efc8c56442a4dfda0a4c814fe007cc2a9
Source1:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{slf4j2_version}#/slf4j-%{slf4j2_version}.tar.gz
Source2:        reactor-pom.xml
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
SLF4J provides the logging API, simple logger and Commons Logging bridge.

%package -n slf4j2
Version:        %{slf4j2_version}
Summary:        SLF4J 2 logging API and JUL and Commons Logging bridges
License:        MIT AND Apache-2.0

%description -n slf4j2
The SLF4J 2 API discovers providers through ServiceLoader. Its bridges
forward java.util.logging and Commons Logging messages to SLF4J 2.

%prep
%setup -q -c -a 1
mv slf4j-v_%{slf4j1_version} legacy
mv slf4j-v_%{slf4j2_version} current
cp -p %{SOURCE2} pom.xml
cp -p current/jcl-over-slf4j/LICENSE.txt LICENSE-jcl.txt
find . -name '*.jar' -delete
%pom_xpath_remove pom:extensions legacy current/parent
%pom_remove_plugin :maven-source-plugin legacy current/parent
%pom_xpath_set pom:properties/pom:required.jdk.version 8 legacy
%pom_xpath_remove "pom:dependency[pom:scope='test']" legacy current/parent

# Maven 3.10 discovers providers through SLF4J 2. Keep the 1.7 API for
# libraries that use StaticLoggerBinder and build both without maven-local.
%pom_xpath_remove "pom:modules/pom:module[not(.='slf4j-api' or .='slf4j-simple' or .='jcl-over-slf4j')]" legacy
%pom_xpath_remove "pom:modules/pom:module[not(.='parent' or .='slf4j-api' or .='slf4j-simple' or .='jul-to-slf4j' or .='jcl-over-slf4j')]" current
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" current/slf4j-api
%pom_xpath_remove -rf "pom:dependency[pom:scope='test']"
%pom_remove_plugin -r :maven-javadoc-plugin
sed -i -e 's/<tasks>/<target>/' -e 's@</tasks>@</target>@' legacy/slf4j-api/pom.xml
%mvn_package :slf4j-reactor __noinstall
%mvn_compat_version "org.slf4j:*:*::%{slf4j2_version}" 2 %{slf4j2_version}
%mvn_package "org.slf4j:*:*::%{slf4j2_version}" slf4j2

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%doc legacy/README.md
%license legacy/LICENSE.txt

%files -n slf4j2 -f .mfiles-slf4j2
%doc current/README.md
%license current/LICENSE.txt LICENSE-jcl.txt

%changelog
%autochangelog
