# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vavr
Version:        1.0.1
Release:        %autorelease
Summary:        Functional programming library for Java
License:        Apache-2.0
URL:            https://github.com/vavr-io/vavr
VCS:            git:https://github.com/vavr-io/vavr.git
#!RemoteAsset:  sha256:23df2c0067a7c2f8e0e2767a1c1c74a993917c3d1734a004ddff4d4c5d7bd5f1
Source0:        https://codeload.github.com/vavr-io/vavr/tar.gz/refs/tags/v%{version}#/vavr-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.vavr:vavr-match)
BuildRequires:  mvn(io.vavr:vavr-match-processor)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Vavr includes immutable collections, functions and types that represent a
result or a failure. It provides pattern matching generated at compile
time.

%prep
%autosetup -n vavr-%{version}
# Build the checked-in generated Java sources and run the pattern processor.
cp -p vavr/pom.xml .
mv vavr/src .
cp -a vavr/src-gen/main/java/. src/main/java/
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent|pom:dependency[pom:scope="test"]'
%pom_xpath_inject pom:project '<groupId>io.vavr</groupId><version>%{version}</version>'
%pom_add_plugin :maven-compiler-plugin . '
    <configuration>
        <annotationProcessors>
            <annotationProcessor>io.vavr.match.PatternsProcessor</annotationProcessor>
        </annotationProcessors>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
