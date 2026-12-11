# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-annotation
Version:        8.1.0
Release:        %autorelease
Summary:        OSGi bundle and versioning annotations
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:b1f418597a5029764973731d9e68835f13eb3bf4e7a69898e690ec50445a7a76
Source0:        https://maven.aliyun.com/repository/central/org/osgi/osgi.annotation/%{version}/osgi.annotation-%{version}-sources.jar
#!RemoteAsset:  sha256:229a7e0c6023e693e50b93bcd30e49d1cd10e519d9615e18696dd0ecfa1b9dd7
Source1:        https://maven.aliyun.com/repository/central/org/osgi/osgi.annotation/%{version}/osgi.annotation-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  unzip

%description
The OSGi annotations record bundle requirements, capabilities, and package
versioning information in Java source files.

%prep
%autosetup -c -T
install -d src/main/java
unzip -q %{SOURCE0} 'org/osgi/*.java' -d src/main/java
cp -p %{SOURCE1} pom.xml
install -Dpm 0644 %{SOURCE2} src/main/resources/META-INF/LICENSE

%check
jar tf target/osgi.annotation-%{version}.jar > jar-contents
grep -Fx org/osgi/annotation/bundle/Capability.class jar-contents
grep -Fx org/osgi/annotation/versioning/Version.class jar-contents

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
