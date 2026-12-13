# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.metatype

Name:           osgi-service-metatype
Version:        1.4.0
Release:        %autorelease
Summary:        OSGi Metatype Service
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:60e1e489b99542c68bfde01f4846d3d8d02b139ecf297e0de7a49afb38e3eeaf
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r7-cmpn-spec-final#/osgi-r7-cmpn-spec-final.tar.gz
#!RemoteAsset:  sha256:47397153d52ba29f4df8e2b83c615d2fcecacae50598832d473532e86105c1ac
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.osgi:org.osgi.framework)

%description
The org.osgi.service.metatype module provides the OSGi metatype service.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-r7-cmpn-spec-final/org.osgi.service.metatype/src/org/osgi \
    osgi-r7-cmpn-spec-final/osgi.companion/legal/jar/LICENSE \
    osgi-r7-cmpn-spec-final/osgi.companion/legal/jar/about.html
cp -a upstream/org.osgi.service.metatype/src/org src/main/java/
rm -r src/main/java/org/osgi/service/metatype/annotations
install -d src/main/resources/OSGI-OPT/src
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
cp -p upstream/osgi.companion/legal/jar/LICENSE src/main/resources/LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2018). All Rights Reserved./" \
    upstream/osgi.companion/legal/jar/about.html > src/main/resources/about.html
cp -p %{SOURCE1} pom.xml
# Older release POMs omit the APIs used to compile their source files.
%pom_add_dep org.osgi:osgi.annotation::provided
%pom_add_dep org.osgi:org.osgi.framework::provided
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%files -f .mfiles
%doc src/main/resources/about.html
%license src/main/resources/LICENSE

%changelog
%autochangelog
