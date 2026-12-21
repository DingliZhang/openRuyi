# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_repo https://maven.aliyun.com/repository/central/org/scala-sbt

Name:           sbt-util
Version:        1.13.2
Release:        %autorelease
Summary:        Control and relation utilities for sbt and Zinc
License:        Apache-2.0
URL:            https://www.scala-sbt.org/
VCS:            git:https://github.com/sbt/sbt.git
#!RemoteAsset:  sha256:8f71e7803494dd7ea65e8b9ce782ca22ecf762b02f1906cdaee6e7d347e51d08
Source0:        https://codeload.github.com/sbt/sbt/tar.gz/refs/tags/v%{version}#/sbt-v%{version}.tar.gz
#!RemoteAsset:  sha256:70ef8915cac9b0cbe93b2af30fce2cea970d2668bcbb346317feb5f45311d9f6
Source1:        %{maven_repo}/util-interface/%{version}/util-interface-%{version}.pom
#!RemoteAsset:  sha256:3e094cdbf2cf1cf5199ba639e0992d10b6fa256c56e684f33ded1fdbf2667729
Source2:        %{maven_repo}/util-control_2.13/%{version}/util-control_2.13-%{version}.pom
#!RemoteAsset:  sha256:ee8345184104a12301a640c65a2d9daaa8be29cae47df78ee69d2693016f9880
Source3:        %{maven_repo}/util-relation_2.13/%{version}/util-relation_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)

%description
Utilities for error handling, process management and bidirectional
relations used by the sbt build tool and the Zinc incremental compiler.

%package interface
Summary:        Java interfaces for sbt logging and compiler diagnostics

%description interface
The xsbti interfaces describe logging, source positions, diagnostic
messages and suggested edits without a dependency on the Scala runtime.

%prep
%setup -q -c -T
# Extract just the upstream modules and their licenses. The sbt build
# tool has other test projects with binary fixtures.
tar -xf %{SOURCE0} --strip-components=1 \
    sbt-%{version}/{LICENSE,NOTICE,README.md,internal/util-interface,internal/util-control,internal/util-relation}
cp -p %{SOURCE1} internal/util-interface/pom.xml
cp -p %{SOURCE2} internal/util-control/pom.xml
cp -p %{SOURCE3} internal/util-relation/pom.xml
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.scala-sbt</groupId>
  <artifactId>sbt-util-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>internal/util-interface</module>
    <module>internal/util-control</module>
    <module>internal/util-relation</module>
  </modules>
</project>
POM
%mvn_package :sbt-util-reactor __noinstall
%mvn_package :util-interface interface

%build -p
# sbt publishes POMs for the libraries. Compile the Scala sources before
# Maven packages the classes and compiles the Java interface module.
for module in internal/util-{control,relation}; do
    mkdir -p "$module/target/classes"
    find "$module/src/main/scala" -name '*.scala' | LC_ALL=C sort > "$module/target/sources"
    scalac -release:8 -encoding UTF-8 -d "$module/target/classes" @"$module/target/sources"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files interface -f .mfiles-interface
%license LICENSE NOTICE

%changelog
%autochangelog
