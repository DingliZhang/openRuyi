# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global api_version 4.0.1
%global compat_version 3.1.0

Name:           javax-servlet-api
Version:        %{api_version}
Release:        %autorelease
Summary:        Java Servlet 4 API
License:        CDDL-1.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://jakarta.ee/
VCS:            git:https://github.com/javaee/servlet-spec.git
#!RemoteAsset:  sha256:2576f742282f88c194a5dddd33bf898e89c035fc253187b531b528df2169bc3e
Source0:        https://codeload.github.com/javaee/servlet-spec/tar.gz/refs/tags/%{version}#/servlet-spec-%{version}.tar.gz
Source1:        javax.servlet-api.pom
Source2:        LICENSE.txt
#!RemoteAsset:  sha256:00538e954d89c91acabecce7c9e483e28ffa9a8680e75a8d2e8681fb9175a413
Source3:        https://codeload.github.com/javaee/servlet-spec/tar.gz/refs/tags/%{compat_version}#/servlet-spec-%{compat_version}.tar.gz
Source4:        servlet31.mf
Source5:        pom.xml
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local

%description
The Java Servlet 4 API defines the javax.servlet classes and interfaces
implemented by servlet containers.

%package 3.1
Version:        %{compat_version}
Summary:        Java Servlet 3.1 API

%description 3.1
The Servlet 3.1 API for containers such as Jetty 9 that implement the
interfaces defined before Servlet 4 added new abstract methods.

%prep
%autosetup -c -n %{name}-%{api_version} -a 3
mv servlet-spec-%{api_version} current
mv servlet-spec-%{compat_version} compat
cp -p %{SOURCE5} pom.xml
cp -p %{SOURCE1} current/pom.xml
for tree in current compat; do
    (
        cd "$tree"/src/main/java
        install -d ../resources
        find javax -type f ! -name '*.java' -exec cp --parents -p '{}' ../resources/ \;
        install -Dpm 0644 %{SOURCE2} ../resources/META-INF/LICENSE.txt
    )
done

cp -p %{SOURCE4} compat/servlet-api.mf
%pom_remove_parent compat
%pom_xpath_remove pom:project/pom:build compat
%pom_add_plugin :maven-jar-plugin compat '
  <configuration>
    <archive><manifestFile>servlet-api.mf</manifestFile></archive>
  </configuration>'

%mvn_package :servlet-apis __noinstall
%mvn_compat_version :javax.servlet-api:%{compat_version} %{compat_version}
%mvn_package :javax.servlet-api:%{compat_version} 3.1
%mvn_file :javax.servlet-api:%{compat_version} %{name}-3.1/javax.servlet-api

%files -f .mfiles
%license current/src/main/resources/META-INF/LICENSE.txt

%files 3.1 -f .mfiles-3.1
%license compat/src/main/resources/META-INF/LICENSE.txt

%changelog
%autochangelog
