# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.apache.felix.resolver

Name:           felix-resolver
Version:        2.0.4
Release:        %autorelease
Summary:        Apache Felix implementation of the OSGi resolver
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:7b40a3d04e40cfc8fc6b23f507bfe64618725978831c05a3395a77b48a256dff
Source0:        https://archive.apache.org/dist/felix/%{artifact}-%{version}-source-release.zip
Source1:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven


BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  unzip

%description
Apache Felix Resolver calculates the wiring between OSGi bundle
capabilities and requirements.

%prep
%autosetup -n %{artifact}-%{version}
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.felix</groupId>'
%pom_xpath_replace pom:project/pom:packaging '<packaging>jar</packaging>'
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin org.apache.rat:apache-rat-plugin

sed 's/@VERSION@/%{version}/g' %{SOURCE1} > bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

install -d src/main/resources/OSGI-OPT/src src/main/resources/META-INF
cp -pr src/main/java/org src/main/resources/OSGI-OPT/src/
cp -pr src/main/resources/org src/main/resources/OSGI-OPT/src/
cp -p LICENSE src/main/resources/META-INF/LICENSE
cp -p src/main/appended-resources/META-INF/DEPENDENCIES src/main/resources/META-INF/
cat NOTICE src/main/appended-resources/META-INF/NOTICE > src/main/resources/META-INF/NOTICE

%files -f .mfiles
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
