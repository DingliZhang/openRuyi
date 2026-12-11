# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-velocity
Version:        2.0
Release:        %autorelease
Summary:        Plexus component for the Apache Velocity engine
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-velocity
VCS:            git:https://github.com/codehaus-plexus/plexus-velocity.git
#!RemoteAsset:  sha256:b298003060a10b3a8dcb81727a70b7911d8803528686d943c9f5c653f7e4a757
Source0:        https://codeload.github.com/codehaus-plexus/plexus-velocity/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
Source1:        Apache-2.0.txt
# Select the shipped Plexus container and Velocity engine.
Patch2000:      2000-use-distribution-plexus-container.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
Plexus Velocity creates a Velocity engine with Plexus configuration and
lifecycle support. Its component descriptor enables standard Plexus lookup.

%prep
%autosetup -N -n %{name}-%{name}-%{version}
sed -i 's/\r$//' pom.xml
%autopatch -p1
install -pm 0644 %{SOURCE1} LICENSE

%check
jar tf target/%{name}-%{version}.jar | grep -Fx 'META-INF/plexus/components.xml'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
