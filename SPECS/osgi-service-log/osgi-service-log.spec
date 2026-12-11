# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.log

Name:           osgi-service-log
Version:        1.3.0
Release:        %autorelease
Summary:        OSGi Log Service
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:201b5923d38cc5c09f2a0aea5a27029f7338dd9040b1ff235591b3dfc0904980
Source0:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}-sources.jar
#!RemoteAsset:  sha256:21c2950c1092fdb38ec084586b8ef5a54e5d1d0495f54a8247e02ebaed44328b
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  unzip

%description
The org.osgi.service.log module provides the OSGi log service.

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
%pom_add_dep org.osgi:org.osgi.framework:1.8.0:provided
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%check
jar tf target/%{artifact}-%{version}.jar > target/jar-contents
grep -Fx org/osgi/service/log/LogService.class target/jar-contents
unzip -p target/%{artifact}-%{version}.jar META-INF/MANIFEST.MF | tr -d '\r' > target/bundle-manifest
grep -Fx 'Bundle-SymbolicName: %{artifact}' target/bundle-manifest
grep -F 'Export-Package: %{artifact};' target/bundle-manifest

%files -f .mfiles
%doc src/main/resources/about.html
%license src/main/resources/LICENSE

%changelog
%autochangelog
