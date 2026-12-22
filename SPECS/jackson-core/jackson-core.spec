# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-core
Version:        2.23.1
Release:        %autorelease
Summary:        Jackson streaming JSON parser and generator
License:        Apache-2.0 AND MIT AND BSD-2-Clause AND BSL-1.0
URL:            https://github.com/FasterXML/jackson-core
VCS:            git:https://github.com/FasterXML/jackson-core.git
#!RemoteAsset:  sha256:357cbc8b0578e2031a784975725e579c5b262859273041afcf26626df47f3fb0
Source0:        https://codeload.github.com/FasterXML/jackson-core/tar.gz/refs/tags/jackson-core-%{version}#/jackson-core-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the distribution Maven toolchain and compile the upstream JPMS descriptor with javac.
Patch2000:      2000-adapt-offline-build.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.randelshofer:fastdoubleparser)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
Provides:       bundled(fastdoubleparser) = 2.0.1

%description
Jackson Core provides streaming APIs for reading and writing JSON, non-
blocking input, and the abstractions used by Jackson's serialization modules.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1
# Expand the upstream version template with the released Maven coordinates.
sed -e 's|@package@|com.fasterxml.jackson.core.json|g' \
    -e 's|@projectversion@|%{version}|g' \
    -e 's|@projectgroupid@|com.fasterxml.jackson.core|g' \
    -e 's|@projectartifactid@|%{name}|g' \
    src/main/java/com/fasterxml/jackson/core/json/PackageVersion.java.in \
    > src/main/java/com/fasterxml/jackson/core/json/PackageVersion.java

%build -a
# Compile the same descriptor used by the upstream Moditect plugin.
javac --release 9 --module-version %{version} --patch-module com.fasterxml.jackson.core=target/classes \
    -d target/module-info/META-INF/versions/9 src/moditect/module-info.java
# The JAR already has a Multi-Release manifest from the Shade build.
jar --update --file target/%{name}-%{version}.jar \
    -C target/module-info META-INF/versions/9/module-info.class
# Use Shade's release POM to generate the installed Maven dependency metadata.
mv .xmvn-reactor .xmvn-reactor-build
%mvn_artifact -DrequiresJava=8 dependency-reduced-pom.xml target/%{name}-%{version}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
