# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.serviceloader

Name:           osgi-service-serviceloader
Version:        1.0.0
Release:        %autorelease
Summary:        OSGi Service Loader Mediator namespace
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:7b991dab1c5f4d2ffcae12800e23a0b7efc3238f91989dd06fc4a726c2a52e38
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r6-cmpn-spec-final#/osgi-r6-cmpn-spec-final.tar.gz
#!RemoteAsset:  sha256:755751ab6c37a1a31afb5b9e4a595c0dd2efd2b50d703b21255b827c50ed6153
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.osgi:org.osgi.resource)

%description
The org.osgi.service.serviceloader module provides the OSGi service loader mediator namespace.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-r6-cmpn-spec-final/org.osgi.service.serviceloader/src/org/osgi \
    osgi-r6-cmpn-spec-final/osgi.companion/legal/jar/LICENSE \
    osgi-r6-cmpn-spec-final/osgi.companion/legal/jar/about.html
cp -a upstream/org.osgi.service.serviceloader/src/org src/main/java/
install -d src/main/resources/OSGI-OPT/src
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
(
    cd src/main/java
    find org -name packageinfo -exec cp --parents -t ../resources {} +
)
cp -p upstream/osgi.companion/legal/jar/LICENSE src/main/resources/LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2015). All Rights Reserved./" \
    upstream/osgi.companion/legal/jar/about.html > src/main/resources/about.html
cp -p %{SOURCE1} pom.xml
# Older release POMs omit the APIs used to compile their source files.
%pom_add_dep org.osgi:osgi.annotation::provided
%pom_add_dep org.osgi:org.osgi.resource::provided
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%files -f .mfiles
%doc src/main/resources/about.html
%license src/main/resources/LICENSE

%changelog
%autochangelog
