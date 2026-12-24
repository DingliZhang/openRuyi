# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reactive-streams
Version:        1.0.4
Release:        %autorelease
Summary:        Reactive Streams interfaces and JDK Flow adapters
License:        MIT-0
URL:            https://www.reactive-streams.org/
VCS:            git:https://github.com/reactive-streams/reactive-streams-jvm.git
#!RemoteAsset:  sha256:3fb80c13d4f4f98b30f65b400413710732c7705b7f0d4614ed9d6b3727ebf32f
Source0:        https://codeload.github.com/reactive-streams/reactive-streams-jvm/tar.gz/refs/tags/v%{version}#/reactive-streams-jvm-v%{version}.tar.gz
#!RemoteAsset:  sha256:54ba23d87a2d438540c99ef8794a0856fc573a256b498678283c3c67ef18ada8
Source1:        https://maven.aliyun.com/repository/central/org/reactivestreams/reactive-streams/%{version}/reactive-streams-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=9

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Reactive Streams defines interfaces for asynchronous streams with
non-blocking back pressure. The Java API includes adapters to and from
the JDK Flow interfaces.

%prep
%autosetup -n reactive-streams-jvm-%{version}
rm -rf gradle/wrapper
cp -p %{SOURCE1} pom.xml
# Include the JDK Flow adapter alongside the four interfaces, as in api/build.gradle.
mv api/src .
mv src/main/java9/org/reactivestreams/FlowAdapters.java src/main/java/org/reactivestreams/
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Bundle-Name>reactive-streams-jvm</Bundle-Name>
      <Bundle-Vendor>Reactive Streams SIG</Bundle-Vendor>
      <Automatic-Module-Name>org.reactivestreams</Automatic-Module-Name>
      <Export-Package>org.reactivestreams</Export-Package>
    </instructions>
  </configuration>'

sed -i 's/\r$//' README.md

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
