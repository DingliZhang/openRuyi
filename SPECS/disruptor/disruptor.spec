# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           disruptor
Version:        4.0.0
Release:        %autorelease
Summary:        Ring buffer and event processing library for Java
License:        Apache-2.0
URL:            https://github.com/LMAX-Exchange/disruptor
VCS:            git:https://github.com/LMAX-Exchange/disruptor.git
#!RemoteAsset:  sha256:20d50ead929c88a2a32723f399850525af6ad2149f4048c9b4a338ddee2e319b
Source0:        https://codeload.github.com/LMAX-Exchange/disruptor/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:a17f1358f18ad7baaae4db3347c200b4f3aedd0d9c776e72acf62994d4c7fbd1
Source1:        https://maven.aliyun.com/repository/central/com/lmax/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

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

%files -f .mfiles
%doc README.adoc
%license LICENCE.txt

%changelog
%autochangelog
