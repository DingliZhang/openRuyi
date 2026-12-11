# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Allow package patches to normalize upstream XML whitespace.
%global _default_patch_flags %{_default_patch_flags} -l

Name:           jackson-databind
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson data binding for Java and JSON
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-databind
VCS:            git:https://github.com/FasterXML/jackson-databind.git
#!RemoteAsset:  sha256:d4bb7b558a3597cf554ca6ee411315eb30226b410c8e4a336dc577b63838ef22
Source0:        https://codeload.github.com/FasterXML/jackson-databind/tar.gz/refs/tags/jackson-databind-%{version}#/jackson-databind-%{version}.tar.gz
# Use the distribution Maven toolchain and compile the upstream JPMS descriptor with javac.
Patch2000:      2000-adapt-offline-build.patch
# Exercise host name serialization and deserialization without external DNS.
Patch2001:      2001-use-localhost-in-address-tests.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations) = 2.21
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:2.21.2)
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

%check
archive=target/%{name}-%{version}.jar
jar --describe-module --file "$archive" --release 9 | grep -F 'com.fasterxml.jackson.databind@%{version}'
jar tf "$archive" > jar-entries
grep -Fx 'com/fasterxml/jackson/databind/ObjectMapper.class' jar-entries
grep -Fx 'META-INF/services/com.fasterxml.jackson.core.ObjectCodec' jar-entries

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
