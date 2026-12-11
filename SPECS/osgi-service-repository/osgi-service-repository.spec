# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.repository

Name:           osgi-service-repository
Version:        1.1.0
Release:        %autorelease
Summary:        OSGi Repository Service
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:d6009acd3b459019c24e5c5f9d6e70b6f52c19c722c3a72d6a1795751eac81cc
Source0:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}-sources.jar
#!RemoteAsset:  sha256:4066fca715aac32fe3ce0bc7bf81297bfd7130ebb6090cc9652adf7b2a807f19
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  unzip

%description
The org.osgi.service.repository module provides the OSGi repository service.

%prep
%autosetup -c -T
install -d src/main/java src/main/resources/OSGI-OPT/src
unzip -q %{SOURCE0} 'org/osgi/*' -d src/main/java
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
unzip -q %{SOURCE0} LICENSE about.html -d src/main/resources
(
    cd src/main/java
    find org -name packageinfo -exec cp --parents -t ../resources {} +
)
cp -p %{SOURCE1} pom.xml
# Older release POMs omit the APIs used to compile their source files.
%pom_add_dep org.osgi:osgi.annotation:8.1.0:provided
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided
%pom_add_dep org.osgi:org.osgi.util.promise:1.2.0:provided
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%check
jar tf target/%{artifact}-%{version}.jar > target/jar-contents
grep -Fx org/osgi/service/repository/Repository.class target/jar-contents
unzip -p target/%{artifact}-%{version}.jar META-INF/MANIFEST.MF | tr -d '\r' > target/bundle-manifest
grep -Fx 'Bundle-SymbolicName: %{artifact}' target/bundle-manifest
grep -F 'Export-Package: %{artifact};' target/bundle-manifest

%files -f .mfiles
%doc src/main/resources/about.html
%license src/main/resources/LICENSE

%changelog
%autochangelog
