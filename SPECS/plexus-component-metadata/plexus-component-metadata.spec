# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-component-metadata
Version:        2.2.0
Release:        %autorelease
Summary:        Maven plugin for generating Plexus component metadata
License:        Apache-2.0
URL:            https://codehaus-plexus.github.io/plexus-containers/
VCS:            git:https://github.com/codehaus-plexus/plexus-containers.git
#!RemoteAsset:  sha256:9525732daf1d2a994b7aeab477319228042f791dbb61a75de257726f10cdb013
Source0:        https://codeload.github.com/codehaus-plexus/plexus-containers/tar.gz/refs/tags/plexus-containers-%{version}#/plexus-containers-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

# Apply downstream build settings for the distribution Maven toolchain.
Patch2000:      2000-configure-offline-plugin-build.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :plexus-component-metadata
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
The Maven plugin generates and merges Plexus component descriptors from Java
source Javadoc tags, compiled class annotations, and existing XML descriptors.

%prep
%autosetup -n plexus-containers-plexus-containers-%{version} -p1
cp -p %{SOURCE1} LICENSE
# The artifact name does not follow Maven's plugin naming conventions.
%pom_xpath_inject "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-plugin-plugin']" \
    '<configuration><goalPrefix>%{name}</goalPrefix></configuration>' %{name}

%files -f .mfiles
%doc README.md ReleaseNotes.md
%license LICENSE

%changelog
%autochangelog
