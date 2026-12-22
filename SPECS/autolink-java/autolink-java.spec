# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           autolink-java
Version:        0.12.0
Release:        %autorelease
Summary:        Plain text link detection for Java
License:        MIT
URL:            https://github.com/robinst/autolink-java
VCS:            git:https://github.com/robinst/autolink-java.git
#!RemoteAsset:  sha256:0c7c85680ffc23bbbb55167385424c6157a55e766e1321566c46de7a5be56da3
Source0:        https://codeload.github.com/robinst/autolink-java/tar.gz/refs/tags/autolink-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Autolink extracts URLs and email addresses from text. It returns
the source offsets and the link type of each match.

%prep
%autosetup -n autolink-java-autolink-%{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
