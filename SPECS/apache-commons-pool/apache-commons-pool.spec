# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-pool
Version:        2.13.1
Release:        %autorelease
Summary:        Apache Commons object pooling library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-pool/
VCS:            git:https://github.com/apache/commons-pool.git
#!RemoteAsset:  sha256:d4ffb11be84b052afd759a423097b2e92f2c3d658bab154ae7360f5f7c71726d
Source0:        https://codeload.github.com/apache/commons-pool/tar.gz/refs/tags/rel/commons-pool-%{version}#/commons-pool-rel-commons-pool-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DbuildNumber.skip=true
BuildOption(build):  -DargLine=

BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
Commons Pool provides interfaces and implementations for pooling reusable
objects. It supports keyed pools, configurable eviction and tracking of
abandoned objects.

%prep
%autosetup -n commons-pool-rel-commons-pool-%{version}
%pom_change_dep org.ow2.asm:asm-util ::any
# JDK 17 and later ignore --illegal-access. Keep the CGLIB --add-opens flag.
sed -i '/--illegal-access=permit/d' pom.xml

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_remove_plugin :apache-rat-plugin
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
module_path=$(xmvn-resolve cglib:cglib)
output=target/commons-pool2-%{version}.jar
jdeps --multi-release 9 --module-path "$module_path" --generate-module-info target/module-src "$output"
descriptor=target/module-src/org.apache.commons.pool2/versions/9/module-info.java
# CGLIB is optional for clients that only use JDK proxies.
sed -i 's/requires \(transitive \)\?cglib;/requires static \1cglib;/' "$descriptor"
javac --release 9 --module-path "$module_path" --patch-module org.apache.commons.pool2=target/classes \
    -d target/module "$descriptor"
jar --update --file "$output" --release 9 -C target/module module-info.class

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
