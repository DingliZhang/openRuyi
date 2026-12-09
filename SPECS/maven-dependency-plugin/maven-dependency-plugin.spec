# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the plugin with the Maven plugins it needs to build itself.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-dependency-plugin
Version:        3.6.1
Release:        %autorelease
Summary:        Maven plugin for processing project dependencies
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-dependency-plugin/
VCS:            git:https://github.com/apache/maven-dependency-plugin.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:532326e018601c362d938db7507c8c131f560e46ffd8e350d73e09e21555a066
Source0:        %{fedora_source}/maven-dependency-plugin.tar.zst/sha512/fe3c5631497e88ab63c0555038755cfe5777e97e8f9a726bb3d8a146a3552afdad47e43e3ff442bacfbab75b2aa56b208f4d81f0b3861f1bbdbbd39c63eaef72/maven-dependency-plugin.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-artifact-transfer)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-analyzer)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-aether-provider)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.aether:aether-api)
BuildRequires:  mvn(org.eclipse.aether:aether-util)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%endif

%description
The Maven Dependency Plugin copies, unpacks, resolves, and analyzes
project dependencies.

%prep
%autosetup -n downstream/%{name}
cp -p %{SOURCE1} LICENSE-2.0.txt

%pom_add_dep org.apache.commons:commons-lang3:3.19.0
%pom_remove_dep :maven-reporting-impl
%pom_remove_dep :maven-reporting-api
%pom_remove_dep :doxia-sink-api
%pom_remove_dep :plexus-i18n
%pom_remove_dep :commons-io
%pom_remove_dep :commons-collections4
%pom_remove_dep :jetty-server
%pom_remove_dep :jetty-util
%pom_remove_dep :jetty-security
rm src/main/java/org/apache/maven/plugins/dependency/analyze/AnalyzeReportMojo.java
rm src/main/java/org/apache/maven/plugins/dependency/analyze/AnalyzeReportRenderer.java

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/maven-dependency-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
