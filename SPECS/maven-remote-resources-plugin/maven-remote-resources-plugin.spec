# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the plugin with the Maven plugins it needs to build itself.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-remote-resources-plugin
Version:        3.1.0
Release:        %autorelease
Summary:        Maven plugin for sharing resource bundles
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-remote-resources-plugin/
VCS:            git:https://github.com/apache/maven-remote-resources-plugin.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:5dfe25c58f02648df0cf5fbb8a55042c1f8045dcc45030ca5074552f9f43258a
Source0:        %{fedora_source}/maven-remote-resources-plugin.tar.zst/sha512/bef06125bfeee831272d97d1fe29d401ef794b216130947ec5d4e5a3a5412226e52ff2d7b150070665d68580641118de12a89cf31cbbeb3d1c203c50f387ac19/maven-remote-resources-plugin.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-resources)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.aether:aether-api)
BuildRequires:  mvn(org.eclipse.aether:aether-util)
%endif

%description
The Maven Remote Resources Plugin creates and consumes resource bundles
containing shared files such as Apache licenses and notices.

%prep
%autosetup -n downstream/%{name}
cp -p %{SOURCE1} LICENSE-2.0.txt

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/maven-remote-resources-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
