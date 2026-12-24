# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mockito
Version:        5.25.0
Release:        %autorelease
Summary:        Mock object library for Java tests
License:        MIT
URL:            https://site.mockito.org/
VCS:            git:https://github.com/mockito/mockito.git
#!RemoteAsset:  sha256:43da755a63a0067e0ed1993ed93636add690bf4bacca0c261009b3e3f039d768
Source0:        https://github.com/mockito/mockito/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:3a4eb3b3935bd091d717a9a5b75e3a9c2480990747e9091dcad6f0f11cb3d7c6
Source1:        https://maven.aliyun.com/repository/central/org/mockito/mockito-core/%{version}/mockito-core-%{version}.pom
#!RemoteAsset:  sha256:b892a4d5ef45b2b5fc542a3d5c129a416f44ee1c932f9ce5b0c168aecddd63e8
Source2:        https://maven.aliyun.com/repository/central/org/mockito/mockito-proxy/%{version}/mockito-proxy-%{version}.pom
#!RemoteAsset:  sha256:6089ca90e59056c2b50446b9877fce904a1ebea0bc801f68c3e3de21e628d09d
Source3:        https://maven.aliyun.com/repository/central/org/mockito/mockito-subclass/%{version}/mockito-subclass-%{version}.pom
#!RemoteAsset:  sha256:36f37746248205e4078478fa488bcf7387bf9b36aa2931da9d76e93d7846ee1c
Source4:        https://maven.aliyun.com/repository/central/org/mockito/mockito-junit-jupiter/%{version}/mockito-junit-jupiter-%{version}.pom
#!RemoteAsset:  sha256:00488a59240def5f92b70430e3d9205678d22235ea35becd3d269666d5141e0e
Source5:        https://maven.aliyun.com/repository/central/org/mockito/mockito-bom/%{version}/mockito-bom-%{version}.pom
# Build the Gradle modules with Maven and copy the inline mock dispatcher as a resource.
Source6:        mockito-reactor.pom
Source7:        mockito-dispatcher.xml
# JUnit is packaged as automatic modules.
Patch2000:      2000-read-junit-platform-commons.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy) >= 1.18.17
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.platform:junit-platform-commons)
BuildRequires:  mvn(org.opentest4j:opentest4j)

%description
Mockito provides mock objects and stubbing and verification APIs for Java
tests. The inline mock maker is part of the core library.

%package proxy
Summary:        Java proxy Mockito mock maker

%description proxy
This artifact selects the Java proxy mock maker for interfaces.

%package subclass
Summary:        Subclass Mockito mock maker

%description subclass
This artifact selects the subclass mock maker.

%package junit-jupiter
Summary:        Mockito extension for JUnit Jupiter

%description junit-jupiter
This module initializes annotated mocks and manages Mockito sessions in
JUnit Jupiter tests.

%package bom
Summary:        Mockito bill of materials

%description bom
The Maven bill of materials manages versions of the Mockito release artifacts.

%prep
%autosetup -p1
rm -rf gradle/wrapper
sed 's/@VERSION@/%{version}/g' %{SOURCE6} > pom.xml
cp -p %{SOURCE1} mockito-core/pom.xml
cp -p %{SOURCE2} mockito-extensions/mockito-proxy/pom.xml
cp -p %{SOURCE3} mockito-extensions/mockito-subclass/pom.xml
cp -p %{SOURCE4} mockito-extensions/mockito-junit-jupiter/pom.xml
cp -p %{SOURCE5} mockito-bom/pom.xml

# Match the Gradle compile-only dependencies of the modular JARs.
%pom_add_dep junit:junit:any:provided mockito-core
%pom_add_dep org.hamcrest:hamcrest:any:provided mockito-core
%pom_add_dep org.opentest4j:opentest4j:any:provided mockito-core
%pom_add_dep org.jspecify:jspecify:any:provided mockito-core
%pom_add_dep org.junit.platform:junit-platform-commons mockito-extensions/mockito-junit-jupiter
%pom_change_dep org.junit.jupiter:junit-jupiter-api ::any:compile mockito-extensions/mockito-junit-jupiter
%pom_change_dep org.mockito:mockito-core ::%{version}:compile mockito-extensions/mockito-proxy

# Package the inline dispatcher as a class loader resource.
%pom_add_plugin :maven-antrun-plugin mockito-core "$(cat %{SOURCE7})"
for module in mockito-core mockito-extensions/mockito-junit-jupiter; do
    %pom_add_plugin org.apache.felix:maven-bundle-plugin "$module" '
      <executions><execution>
        <phase>process-classes</phase><goals><goal>manifest</goal></goals>
      </execution></executions>'
    %pom_add_plugin :maven-jar-plugin "$module" '
      <configuration>
        <archive><manifestFile>target/classes/META-INF/MANIFEST.MF</manifestFile></archive>
        <excludes><exclude>**/bytebuddy/inject/*.class</exclude></excludes>
      </configuration>'
done
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive" '
  <manifestEntries>
    <Premain-Class>org.mockito.internal.PremainAttach</Premain-Class>
    <Can-Retransform-Classes>true</Can-Retransform-Classes>
  </manifestEntries>' mockito-core

%mvn_package :mockito-reactor __noinstall
%mvn_package :mockito-proxy proxy
%mvn_package :mockito-subclass subclass
%mvn_package :mockito-junit-jupiter junit-jupiter
%mvn_package :mockito-bom bom

%build -a
# Register the published POMs with their original runtime scopes.
rm -f .xmvn-reactor
%mvn_artifact -Dtype=pom %{SOURCE5}
%mvn_artifact -DrequiresJava=11 %{SOURCE1} mockito-core/target/mockito-core-%{version}.jar
%mvn_artifact -DrequiresJava=11 %{SOURCE2} mockito-extensions/mockito-proxy/target/mockito-proxy-%{version}.jar
%mvn_artifact -DrequiresJava=11 %{SOURCE3} mockito-extensions/mockito-subclass/target/mockito-subclass-%{version}.jar
%mvn_artifact -DrequiresJava=11 %{SOURCE4} mockito-extensions/mockito-junit-jupiter/target/mockito-junit-jupiter-%{version}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%files proxy -f .mfiles-proxy
%license LICENSE

%files subclass -f .mfiles-subclass
%license LICENSE

%files junit-jupiter -f .mfiles-junit-jupiter
%license LICENSE

%files bom -f .mfiles-bom
%license LICENSE

%changelog
%autochangelog
