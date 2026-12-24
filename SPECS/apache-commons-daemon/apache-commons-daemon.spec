# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-daemon
Version:        1.6.1
Release:        %autorelease
Summary:        Apache Commons Daemon Java API
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-daemon/
VCS:            git:https://github.com/apache/commons-daemon.git
#!RemoteAsset:  sha256:30677a5c1ba802293b87be53375e219a47c01fa21f2bfa013c0335738d3d2efc
Source0:        https://codeload.github.com/apache/commons-daemon/tar.gz/refs/tags/rel/commons-daemon-%{version}#/commons-daemon-rel-commons-daemon-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pmodule-name
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DbuildNumber.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Commons Daemon provides the Java interfaces and loader for managing
the lifecycle of Java applications running as system services.

%prep
%autosetup -n commons-daemon-rel-commons-daemon-%{version}
rm -f src/site/resources/profile.jacoco

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# Use the JDK tools directly for the parent's multi-release descriptor.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'

%build -a
output=target/commons-daemon-%{version}.jar
module=org.apache.commons.daemon
jdeps --multi-release 9 --generate-module-info target/module-src "$output"
javac --release 9 --patch-module "$module"=target/classes     -d target/module "target/module-src/$module/versions/9/module-info.java"
jar --update --file "$output" --release 9 -C target/module module-info.class

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
