# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-core
Version:        6.0.0
Release:        %autorelease
Summary:        OSGi Core Release 6 APIs
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:7ba9e87b75b85ffc163fb3a60b78a5eeec82cbb011fa97d049588ad1657177a5
Source0:        https://maven.aliyun.com/repository/central/org/osgi/org.osgi.core/%{version}/org.osgi.core-%{version}-sources.jar
#!RemoteAsset:  sha256:42a22743fb32df6543536f78add4fcfd2557c8af5d0bf0aff5ba9d7491cde350
Source1:        https://maven.aliyun.com/repository/central/org/osgi/org.osgi.core/%{version}/org.osgi.core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  unzip

%description
The OSGi Core APIs include framework interfaces, resource and wiring APIs,
and utilities for tracking bundles and services.

%prep
%autosetup -c -T
install -d src/main/java
unzip -q %{SOURCE0} 'org/osgi/*.java' -d src/main/java
unzip -q %{SOURCE0} LICENSE about.html
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
cp -p %{SOURCE1} pom.xml
# Package annotations record API versioning and are only needed at compile time.
sed -i '/<\/project>/i\  <dependencies><dependency><groupId>org.osgi</groupId><artifactId>osgi.annotation</artifactId><version>8.1.0</version><scope>provided</scope></dependency></dependencies>' pom.xml

%check
jar tf target/org.osgi.core-%{version}.jar > jar-contents
grep -Fx org/osgi/framework/Bundle.class jar-contents
grep -Fx org/osgi/resource/Wiring.class jar-contents
grep -Fx org/osgi/util/tracker/ServiceTracker.class jar-contents

%files -f .mfiles
%doc about.html
%license LICENSE

%changelog
%autochangelog
