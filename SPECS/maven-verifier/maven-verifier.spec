# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 2.0.0-M1

Name:           maven-verifier
Version:        2.0.0~M1
Release:        %autorelease
Summary:        Integration test utilities for Maven projects
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-verifier/
VCS:            git:https://github.com/apache/maven-verifier.git
#!RemoteAsset:  sha256:f3f90b7672698e66583e86e676771fd339bd84a51514e818a064a6defa903bf1
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{upstream_version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-http)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:37)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-embedder)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  unzip

%description
Maven Verifier runs Maven projects and checks the build log, output
files, artifact paths, and exit status.

%prep
%autosetup -n %{name}-%{upstream_version}

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
jar tf target/%{name}-%{upstream_version}.jar > target/jar-contents
grep -Fx 'org/apache/maven/shared/verifier/Verifier.class' target/jar-contents
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
