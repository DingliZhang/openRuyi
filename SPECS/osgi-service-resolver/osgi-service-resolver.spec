# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.resolver

Name:           osgi-service-resolver
Version:        1.1.1
Release:        %autorelease
Summary:        OSGi Resolver Service
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:852a0c4baec0f76725188ee0ad27858f1dc3738f9c02fabfcaa4ca054a359c67
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r8-core-final#/osgi-r8-core-final.tar.gz
#!RemoteAsset:  sha256:b8f3149652e899d9d163fcf204a483d42abbf4ea13ffecc8d9a3322c817ce1c2
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.resource)

%description
The org.osgi.service.resolver module provides the OSGi resolver service.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-r8-core-final/org.osgi.service.resolver/src/org/osgi \
    osgi-r8-core-final/osgi.companion/legal/jar/LICENSE \
    osgi-r8-core-final/osgi.companion/legal/jar/about.html
cp -a upstream/org.osgi.service.resolver/src/org src/main/java/
install -d src/main/resources/OSGI-OPT/src
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
cp -p upstream/osgi.companion/legal/jar/LICENSE src/main/resources/LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2020). All Rights Reserved./" \
    upstream/osgi.companion/legal/jar/about.html > src/main/resources/about.html
cp -p %{SOURCE1} pom.xml
# Older release POMs omit the APIs used to compile their source files.
%pom_remove_dep org.osgi:osgi.core
%pom_add_dep org.osgi:org.osgi.framework::provided
%pom_add_dep org.osgi:org.osgi.resource::provided
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%files -f .mfiles
%doc src/main/resources/about.html
%license src/main/resources/LICENSE

%changelog
%autochangelog
