# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-reporting-api
Version:        3.1.1
Release:        %autorelease
Summary:        Report generation API for Apache Maven
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-reporting-api/
VCS:            git:https://github.com/apache/maven-reporting-api.git
#!RemoteAsset:  sha256:3ce3604002dd5f4698ed4068ea74254f95e2988007486f4e05cecd5ae55dd586
Source0:        https://archive.apache.org/dist/maven/reporting/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -DjavaVersion=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:34)
BuildRequires:  unzip

%description
The Maven Reporting API defines the interfaces that Maven plugins use to
generate project reports through Doxia.

%prep
%autosetup

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
jar tf target/%{name}-%{version}.jar > target/jar-contents
grep -Fx 'org/apache/maven/reporting/MavenReport.class' target/jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
