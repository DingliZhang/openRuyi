# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Allow package patches to normalize upstream XML whitespace.
%global _default_patch_flags %{_default_patch_flags} -l

Name:           jackson-annotations
Version:        2.21
Release:        %autorelease
Summary:        Core Jackson data-binding annotations
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-annotations
VCS:            git:https://github.com/FasterXML/jackson-annotations.git
#!RemoteAsset:  sha256:5b5147291a169c0118ed70233ff73e6c124121f0b5b3b1022073da0606ffbd57
Source0:        https://codeload.github.com/FasterXML/jackson-annotations/tar.gz/refs/tags/jackson-annotations-%{version}#/jackson-annotations-%{version}.tar.gz
# Use the distribution Maven toolchain and compile the upstream JPMS descriptor with javac.
Patch2000:      2000-adapt-offline-build.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:2.21)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
Jackson annotations control property names, visibility, type information,
and serialization for the Jackson family of JSON libraries.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1

%build -a
# Compile the same descriptor used by the upstream Moditect plugin.
javac --release 9 --module-version %{version} --patch-module com.fasterxml.jackson.annotation=target/classes \
    -d target/module-info src/moditect/module-info.java
jar --update --file target/%{name}-%{version}.jar \
    -C target/module-info module-info.class

%check
archive=target/%{name}-%{version}.jar
jar --describe-module --file "$archive" | grep -F 'com.fasterxml.jackson.annotation@%{version}'
jar tf "$archive" > jar-entries
grep -Fx 'com/fasterxml/jackson/annotation/JsonProperty.class' jar-entries

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
