# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           apache-commons-csv
Version:        1.14.1
Release:        %autorelease
Summary:        Library for reading and writing CSV files
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-csv/
VCS:            git:https://github.com/apache/commons-csv.git
#!RemoteAsset:  sha256:e3dca128cca382926f4db39f690aa7193ef7aeb933c54820c47041cf733fbc82
Source0:        https://codeload.github.com/apache/commons-csv/tar.gz/refs/tags/rel/commons-csv-%{version}#/commons-csv-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -DbuildNumber.skip=true

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.h2database:h2)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)

%description
Apache Commons CSV reads and writes delimited text. It provides predefined
formats for common CSV dialects and allows customization of quoting,
escaping and record separators.

%prep
%autosetup -n commons-csv-rel-commons-csv-%{version}

# Commons Parent 65 predates the shared test version properties.
%pom_remove_dep org.mockito:mockito-core
%pom_add_dep org.mockito:mockito-core::test
%pom_remove_dep org.openjdk.jmh:jmh-core
%pom_add_dep org.openjdk.jmh:jmh-core::test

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
module_path="$(xmvn-resolve commons-io:commons-io):$(xmvn-resolve commons-codec:commons-codec)"
output=target/commons-csv-%{version}.jar
jdeps --multi-release 9 --module-path "$module_path" --generate-module-info target/module-src "$output"
javac --release 9 --module-path "$module_path" --patch-module org.apache.commons.csv=target/classes \
    -d target/module target/module-src/org.apache.commons.csv/versions/9/module-info.java
jar --update --file "$output" --release 9 -C target/module module-info.class

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
