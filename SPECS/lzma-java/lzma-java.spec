# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lzma-java
Version:        1.3
Release:        %autorelease
Summary:        Java streams for LZMA compression
License:        Apache-2.0
URL:            https://github.com/jponge/lzma-java
VCS:            git:https://github.com/jponge/lzma-java.git
#!RemoteAsset:  sha256:c89a728e482f436f5f2aa6fa60d8f4de9ce185319f7d234ca315b335a9b63a79
Source0:        https://codeload.github.com/jponge/lzma-java/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
LZMA Java provides compression and decompression through Java input
and output streams.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-compiler-plugin
# The upstream round-trip tests use a JAR as opaque compressed data.
# Build the fixture from this release instead of using the bundled classes.
rm src/test/resources/ajar.jar
jar --create --file src/test/resources/ajar.jar -C src/main java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
