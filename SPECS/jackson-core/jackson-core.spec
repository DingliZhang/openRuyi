# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-core
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson streaming JSON parser and generator
License:        Apache-2.0 AND MIT AND BSD-2-Clause AND BSL-1.0
URL:            https://github.com/FasterXML/jackson-core
VCS:            git:https://github.com/FasterXML/jackson-core.git
#!RemoteAsset:  sha256:b62e37ca85b4d097295ab5582e1e31a541ca87e84643ad650f6c8d1146959628
Source0:        https://codeload.github.com/FasterXML/jackson-core/tar.gz/refs/tags/jackson-core-%{version}#/jackson-core-%{version}.tar.gz
# Use the distribution Maven toolchain and compile the upstream JPMS descriptor with javac.
Patch2000:      2000-adapt-offline-build.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(ch.randelshofer:fastdoubleparser) = 2.0.1
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:2.21.2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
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

%check
archive=target/%{name}-%{version}.jar
jar --describe-module --file "$archive" --release 9 | grep -F 'com.fasterxml.jackson.core@%{version}'
jar tf "$archive" > jar-entries
grep -Fx 'com/fasterxml/jackson/core/JsonFactory.class' jar-entries
grep -Fx 'META-INF/services/com.fasterxml.jackson.core.JsonFactory' jar-entries
version=%{version}
parser="com/fasterxml/jackson/core/internal/shaded/fdp/v${version//./_}"
grep -Fx "$parser/JavaDoubleParser.class" jar-entries
grep -Fx "META-INF/versions/21/$parser/FastDoubleSwar.class" jar-entries

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
