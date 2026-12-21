# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-velocity
Version:        2.4.1
Release:        %autorelease
Summary:        Plexus component for the Apache Velocity engine
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-velocity
VCS:            git:https://github.com/codehaus-plexus/plexus-velocity.git
#!RemoteAsset:  sha256:0eeddfee378fde64b4ae36f0283ccef2452daba07f2f10eace3cfc33aa3999cb
Source0:        https://codeload.github.com/codehaus-plexus/plexus-velocity/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Plexus Velocity provides an injectable Velocity template engine for
Plexus applications and Maven plugins.

%prep
%autosetup -n %{name}-%{name}-%{version}

# Use the Sisu annotation processor to bootstrap the component index.
%pom_remove_plugin :sisu-maven-plugin
%pom_add_dep org.eclipse.sisu:org.eclipse.sisu.inject::provided
processor_path=$(xmvn-resolve -c org.eclipse.sisu:org.eclipse.sisu.inject javax.inject:javax.inject)
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . "
  <configuration>
    <proc>full</proc>
    <compilerArgs><arg>-processorpath</arg><arg>$processor_path</arg></compilerArgs>
    <annotationProcessors>
      <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
    </annotationProcessors>
  </configuration>"

%build -a
test -s target/classes/META-INF/sisu/javax.inject.Named

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
