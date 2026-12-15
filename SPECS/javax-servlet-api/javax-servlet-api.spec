# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javax-servlet-api
Version:        4.0.1
Release:        %autorelease
Summary:        Java Servlet 4 API
License:        CDDL-1.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://jakarta.ee/
VCS:            git:https://github.com/javaee/servlet-spec.git
#!RemoteAsset:  sha256:2576f742282f88c194a5dddd33bf898e89c035fc253187b531b528df2169bc3e
Source0:        https://codeload.github.com/javaee/servlet-spec/tar.gz/refs/tags/%{version}#/servlet-spec-%{version}.tar.gz
Source1:        javax.servlet-api.pom
Source2:        LICENSE.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local

%description
The Java Servlet 4 API defines the javax.servlet classes and interfaces
implemented by servlet containers.

%prep
%autosetup -n servlet-spec-%{version}
cp -p %{SOURCE1} pom.xml
pushd src/main/java
    install -d ../resources
    find javax -type f ! -name '*.java' -exec cp --parents -p '{}' ../resources/ \;
    install -Dpm 0644 %{SOURCE2} ../resources/META-INF/LICENSE.txt
popd

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE.txt

%changelog
%autochangelog
