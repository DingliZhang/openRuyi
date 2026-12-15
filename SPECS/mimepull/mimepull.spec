# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           mimepull
Version:        1.11.0
Release:        %autorelease
Summary:        Streaming parser for multipart MIME messages
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/metro-mimepull
VCS:            git:https://github.com/eclipse-ee4j/metro-mimepull.git
#!RemoteAsset:  sha256:9963c145b482c61748a6f6621dcf702850da105a72427450aca19f6393ba0abd
Source0:        https://codeload.github.com/eclipse-ee4j/metro-%{name}/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:2.0.6)

%description
MIMEpull exposes message parts and headers as a stream. Applications can
read attachments on demand and move large parts to temporary files.

%prep
%autosetup -n metro-%{name}-%{version}
%pom_xpath_set pom:project/pom:parent/pom:version 2.0.6
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_set 'pom:instructions/pom:Implementation-Build-Id' '%{version}'

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
