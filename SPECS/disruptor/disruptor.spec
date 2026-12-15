# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           disruptor
Version:        3.4.4
Release:        %autorelease
Summary:        Ring buffer and event processing library for Java
License:        Apache-2.0
URL:            https://github.com/LMAX-Exchange/disruptor
VCS:            git:https://github.com/LMAX-Exchange/disruptor.git
#!RemoteAsset:  sha256:7fe7df10ea6d0f0b87442aafe2420a28250835e975a542b8c490a72a0e205b5c
Source0:        https://codeload.github.com/LMAX-Exchange/disruptor/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:df840dacb358bdec8e9c16409721e4b0eb0524617d42426df728376fc587422f
Source1:        https://maven.aliyun.com/repository/central/com/lmax/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest)

%description
The LMAX Disruptor coordinates producers and consumers of events through
a preallocated ring buffer. Consumers can process events in parallel or
wait for earlier stages to finish.

%prep
%autosetup
rm -rf gradle/wrapper
cp -p %{SOURCE1} pom.xml
# Use the release POM with the manifest attributes from build.gradle.
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Automatic-Module-Name>com.lmax.disruptor</Automatic-Module-Name>
      <Bundle-DocURL>%{url}</Bundle-DocURL>
      <Bundle-Name>${project.name}</Bundle-Name>
      <Bundle-Vendor>LMAX Disruptor Development Team</Bundle-Vendor>
    </instructions>
  </configuration>'
# Hamcrest 2 no longer needs the Factory marker on custom matcher methods.
%pom_add_dep org.hamcrest:hamcrest::test
sed -i '/import org.hamcrest.Factory;/d; /@Factory/d' \
    src/test/java/com/lmax/disruptor/RingBufferEventMatcher.java

%files -f .mfiles
%doc README.md
%license LICENCE.txt

%changelog
%autochangelog
