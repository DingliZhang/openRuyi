# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           agrona
Version:        2.7.2
Release:        %autorelease
Summary:        High-performance Java data structures and concurrent utilities
License:        Apache-2.0
URL:            https://github.com/real-logic/agrona
VCS:            git:https://github.com/real-logic/agrona.git
#!RemoteAsset:  sha256:98995dcb74450f3e21958d0001208e0ea03c064a8576b735b755c3e88993f015
Source0:        https://codeload.github.com/real-logic/agrona/tar.gz/refs/tags/%{version}#/agrona-%{version}.tar.gz
#!RemoteAsset:  sha256:77b39c8c87b6c120a1e43d0a157894f20b3df7315c3f819b51aad295d202ebdc
Source1:        https://maven.aliyun.com/repository/central/org/agrona/agrona/%{version}/agrona-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Agrona provides primitive collections, buffers, queues and counters for
Java applications with low latency requirements.

%prep
%autosetup
rm -rf gradle/wrapper
cp -p %{SOURCE1} pom.xml
mkdir src
mv agrona/src/main src/

# Preserve the module and bundle names from the upstream Gradle build.
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Automatic-Module-Name>org.agrona.core</Automatic-Module-Name>
      <Bundle-Name>org.agrona.core</Bundle-Name>
      <Bundle-SymbolicName>org.agrona.core</Bundle-SymbolicName>
      <Implementation-Title>Agrona</Implementation-Title>
      <Implementation-Vendor>Real Logic Limited</Implementation-Vendor>
      <Implementation-Version>${project.version}</Implementation-Version>
      <Export-Package>org.agrona,org.agrona.*</Export-Package>
    </instructions>
  </configuration>'

%build -p
# Upstream generates the long-valued collections from the int implementations.
java src/main/java/org/agrona/generation/SpecialisationGenerator.java
cp -a build/generated-src/org src/main/java/

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
