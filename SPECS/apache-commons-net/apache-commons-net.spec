# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-net
Version:        3.13.0
Release:        %autorelease
Summary:        Apache Commons clients for Internet protocols
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-net/
VCS:            git:https://github.com/apache/commons-net.git
#!RemoteAsset:  sha256:23d1535af3f2215fc7567b07c242ff5f3a96b6403d4e96303a0ebe0c42feb4b1
Source0:        https://codeload.github.com/apache/commons-net/tar.gz/refs/tags/rel/commons-net-%{version}#/commons-net-rel-commons-net-%{version}.tar.gz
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
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Commons Net implements clients for network protocols including FTP,
SMTP, IMAP, POP3, Telnet, NTP and DNS.

%prep
%autosetup -n commons-net-rel-commons-net-%{version}
%pom_remove_plugin :jacoco-maven-plugin
# The main library already contains the FTP client. Omit the FTP-only and examples JARs.
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :exec-maven-plugin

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
output=target/commons-net-%{version}.jar
module=org.apache.commons.net
module_path=$(xmvn-resolve commons-io:commons-io)
jdeps --multi-release 9 --module-path "$module_path" --generate-module-info target/module-src "$output"
javac --release 9 --module-path "$module_path" --patch-module "$module"=target/classes     -d target/module "target/module-src/$module/versions/9/module-info.java"
jar --update --file "$output" --release 9 -C target/module module-info.class

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
