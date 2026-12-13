# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.util.function

Name:           osgi-util-function
Version:        1.2.0
Release:        %autorelease
Summary:        OSGi Functional interfaces
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:df4a3ca1d4062e6de9c240e7c40fc2924aec465715dbecdc2234efdee294d566
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r8-cmpn-final#/osgi-r8-cmpn-final.tar.gz
#!RemoteAsset:  sha256:f4edd84181157d436818d46565d480379c1b07001d5cb130b406719729115ea8
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
The org.osgi.util.function module provides the OSGi functional interfaces.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-r8-cmpn-final/org.osgi.util.function/src/org/osgi \
    osgi-r8-cmpn-final/LICENSE \
    osgi-r8-cmpn-final/NOTICE
cp -a upstream/org.osgi.util.function/src/org src/main/java/
install -d src/main/resources/OSGI-OPT/src
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
install -Dpm 0644 upstream/LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 upstream/NOTICE src/main/resources/META-INF/NOTICE
cp -p %{SOURCE1} pom.xml
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
