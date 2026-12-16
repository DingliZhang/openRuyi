# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-databind
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson data binding for Java and JSON
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-databind
VCS:            git:https://github.com/FasterXML/jackson-databind.git
#!RemoteAsset:  sha256:d4bb7b558a3597cf554ca6ee411315eb30226b410c8e4a336dc577b63838ef22
Source0:        https://codeload.github.com/FasterXML/jackson-databind/tar.gz/refs/tags/jackson-databind-%{version}#/jackson-databind-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Adjust the test dependencies and compiler options for the offline build.
Patch2000:      2000-adapt-offline-build.patch
# Exercise host name serialization and deserialization without external DNS.
Patch2001:      2001-use-localhost-in-address-tests.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-suite-engine)

%description
Jackson Databind maps Java values to and from JSON and provides a JSON tree
model and a module API for extensions.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1
# Omit release checks and metadata that are not used in the RPM.
%pom_remove_plugin org.jacoco:jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin org.cyclonedx:cyclonedx-maven-plugin
%pom_remove_plugin org.gradlex:gradle-module-metadata-maven-plugin
# Generate PackageVersion and compile the JPMS descriptor below.
%pom_remove_plugin com.google.code.maven-replacer-plugin:replacer
%pom_remove_plugin org.moditect:moditect-maven-plugin

# Expand the upstream version template with the released Maven coordinates.
sed -e 's|@package@|com.fasterxml.jackson.databind.cfg|g' \
    -e 's|@projectversion@|%{version}|g' \
    -e 's|@projectgroupid@|com.fasterxml.jackson.core|g' \
    -e 's|@projectartifactid@|%{name}|g' \
    src/main/java/com/fasterxml/jackson/databind/cfg/PackageVersion.java.in \
    > src/main/java/com/fasterxml/jackson/databind/cfg/PackageVersion.java

%build -a
annotations=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations)
core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core)
# Compile the same descriptor used by the upstream Moditect plugin.
javac --release 9 --module-version %{version} --module-path "$annotations:$core" \
    --patch-module com.fasterxml.jackson.databind=target/classes \
    -d target/module-info/META-INF/versions/9 src/moditect/module-info.java
printf '%s\n' 'Multi-Release: true' > target/module-info.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/module-info.mf \
    -C target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
