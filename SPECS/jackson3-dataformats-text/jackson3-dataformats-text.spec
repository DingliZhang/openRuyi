# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson3-dataformats-text
Version:        3.1.9
Release:        %autorelease
Summary:        Additional text formats for Jackson 3
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://github.com/FasterXML/jackson-dataformats-text
VCS:            git:https://github.com/FasterXML/jackson-dataformats-text.git
#!RemoteAsset:  sha256:ea38e96e49b7c8d3f9d658b735ed0c0d0d86ff338aeb98cbacfa6ac322bdec07
Source0:        https://codeload.github.com/FasterXML/jackson-dataformats-text/tar.gz/refs/tags/jackson-dataformats-text-%{version}#/jackson-dataformats-text-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

# Provide scanner state in the TOML skeleton for the packaged JFlex.
Patch2000:      2000-adapt-toml-skeleton-to-system-jflex.patch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(tools.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(tools.jackson.core:jackson-core)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(de.jflex:jflex-maven-plugin)
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine)

%description
This package provides Jackson 3 parsers and generators for CSV,
Java properties, TOML and YAML. The YAML module uses SnakeYAML Engine.

%prep
%autosetup -n jackson-dataformats-text-jackson-dataformats-text-%{version} -p1
cp -p toml/LICENSE LICENSE.toml
# SnakeYAML Engine 2.x exports the same API under its versioned JPMS name.
sed -i 's/requires org.snakeyaml.engine;/requires org.snakeyaml.engine.v2;/' yaml/src/main/java/module-info.java
# The distribution build does not publish SBOMs or Gradle metadata.
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:dependency[pom:scope='test']" toml

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE.toml

%changelog
%autochangelog
