# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the plugin with the Maven plugins it needs to build itself.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-assembly-plugin
Version:        3.7.1
Release:        %autorelease
Summary:        Maven plugin for building distribution archives
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-assembly-plugin/
VCS:            git:https://github.com/apache/maven-assembly-plugin.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:2b72b1032808d9454ffd39d871716ecbe16cdc252ed0c83a4e8211ac983f72a5
Source0:        %{fedora_source}/maven-assembly-plugin.tar.zst/sha512/56945c21e9c4b06eaadbbb09909e986cdcd87186b2d8352cf95295ee9a28727d09bfd30bdfe62bded2452ff789a33bb43977d42ac1a529c995b322c27e9c4ed2/maven-assembly-plugin.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
The Maven Assembly Plugin collects files and Maven artifacts into
distribution archives according to assembly descriptors.

%prep
%autosetup -n downstream/%{name}
cp -p %{SOURCE1} LICENSE-2.0.txt

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/maven-assembly-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
