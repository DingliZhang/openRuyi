# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson3-core
Version:        3.3.1
Release:        %autorelease
Summary:        Jackson 3 streaming JSON parser and generator
License:        Apache-2.0 AND MIT AND BSD-2-Clause AND BSL-1.0
URL:            https://github.com/FasterXML/jackson-core
VCS:            git:https://github.com/FasterXML/jackson-core.git
#!RemoteAsset:  sha256:34ef0f92dacde2e62a5225d9ea308561ce5b3499da7731803b12f55c95558b53
Source0:        https://codeload.github.com/FasterXML/jackson-core/tar.gz/refs/tags/jackson-core-%{version}#/jackson-core-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(tools.jackson:jackson-base:pom:)
BuildRequires:  mvn(ch.randelshofer:fastdoubleparser)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
Provides:       bundled(fastdoubleparser) = 2.0.1

%description
Jackson Core provides streaming APIs for reading and writing JSON,
non-blocking input and the interfaces used by Jackson 3 data formats.

%prep
%autosetup -n jackson-core-jackson-core-%{version}
# Omit coverage reports and release metadata from the distribution build.
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :gradle-module-metadata-maven-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"

%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :moditect-maven-plugin

%build -a
# Restore the upstream JPMS descriptor after relocating FastDoubleParser.
jar --update --file target/jackson-core-%{version}.jar -C target/classes module-info.class
# The relocated parser is private. Install the POM produced by Shade.
mv .xmvn-reactor .xmvn-reactor-build
%mvn_artifact -DrequiresJava=17 dependency-reduced-pom.xml target/jackson-core-%{version}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
