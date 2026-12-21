# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-reporting-api
Version:        4.1.0
Release:        %autorelease
Summary:        Report generation API for Apache Maven
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-reporting-api/
VCS:            git:https://github.com/apache/maven-reporting-api.git
#!RemoteAsset:  sha256:4811844a112ebb88efc91ab06d5a572519e3effe4327c5bf89cda6352063da86
Source0:        https://archive.apache.org/dist/maven/reporting/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DjavaVersion=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:50)
BuildRequires:  unzip

%description
The Maven Reporting API defines the interfaces that Maven plugins use to
generate project reports through Doxia.

%prep
%autosetup

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

sed -i 's/\r$//' README.md

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
