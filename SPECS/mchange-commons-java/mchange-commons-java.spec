# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mchange-commons-java
Version:        0.7.1
Release:        %autorelease
Summary:        Java utilities and code generators for mchange libraries
License:        LGPL-2.1-or-later OR EPL-1.0
URL:            https://github.com/swaldman/mchange-commons-java
VCS:            git:https://github.com/swaldman/mchange-commons-java.git
#!RemoteAsset:  sha256:b5a210ac2c18fca14500d1ebce96cb86f48407498d21848459a1bdeaea6a138e
Source0:        https://codeload.github.com/swaldman/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:eb0ff3e77b0719096bd578c2487051a227e8fb6a2c3b6a88b4c813c9d0e3a22c
Source1:        https://maven.aliyun.com/repository/central/com/mchange/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.typesafe:config)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
This library provides configuration, logging, asynchronous tasks, resource
pooling and Java code generators for c3p0 and other mchange projects.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/java
mv src/com src/main/java/
mv resources src/main/
%pom_change_dep log4j:log4j org.apache.logging.log4j:log4j-1.2-api:any
%pom_add_plugin :maven-jar-plugin . '
    <configuration>
      <archive>
        <manifestEntries>
          <Automatic-Module-Name>com.mchange.mchangecommonsjava</Automatic-Module-Name>
        </manifestEntries>
      </archive>
    </configuration>'

%files -f .mfiles
%license LICENSE LICENSE-EPL LICENSE-LGPL

%changelog
%autochangelog
