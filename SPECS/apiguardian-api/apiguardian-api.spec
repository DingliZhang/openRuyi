# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apiguardian-api
Version:        1.1.2
Release:        %autorelease
Summary:        Annotation for describing Java API stability
License:        Apache-2.0
URL:            https://github.com/apiguardian-team/apiguardian
#!RemoteAsset:  sha256:59655868b2f301868ae85745d3e003e17f7d75608f9d5dac8879c3f5d0e970ec
Source0:        %{url}/archive/refs/tags/r%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:32355081d109095c3d5d374d5a43b4f4c1b75d549e983ef50723e2772e5302a0
Source1:        https://maven.aliyun.com/repository/central/org/apiguardian/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8
BuildRequires:  maven-local

%description
The API Guardian annotation declares the support status of a public Java API.

%prep
%autosetup -n apiguardian-r%{version}
# Use the artifact metadata published by the Gradle release.
install -pm 0644 %{SOURCE1} pom.xml
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE

%build -p
# Compile the JPMS descriptor separately, following the original Gradle build.
javac --release 9 --module-version %{version} \
    --module-source-path src/module/java --patch-module org.apiguardian.api=src/main/java \
    --module org.apiguardian.api -d module-classes
install -pm 0644 module-classes/org.apiguardian.api/module-info.class src/main/resources/

%check
jar --describe-module --file target/%{name}-%{version}.jar | grep -F 'exports org.apiguardian.api'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
