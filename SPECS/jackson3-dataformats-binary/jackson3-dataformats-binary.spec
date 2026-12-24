# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson3-dataformats-binary
Version:        3.3.1
Release:        %autorelease
Summary:        CBOR and Smile support for Jackson 3
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-dataformats-binary
VCS:            git:https://github.com/FasterXML/jackson-dataformats-binary.git
#!RemoteAsset:  sha256:0fee4d0874003ea8548d2253bc9c0deca4cbe9a13c9ff4d0f5cf6980304a1ffd
Source0:        https://codeload.github.com/FasterXML/jackson-dataformats-binary/tar.gz/refs/tags/jackson-dataformats-binary-%{version}#/jackson-dataformats-binary-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -pl
BuildOption(build):  cbor,smile
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(tools.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(tools.jackson.core:jackson-core)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
This package provides parsers and generators for the CBOR and Smile
binary formats, using the Jackson 3 streaming and data binding APIs.

%prep
%autosetup -n jackson-dataformats-binary-jackson-dataformats-binary-%{version}
# The distribution build does not publish SBOMs or Gradle metadata.
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_remove_plugin :jacoco-maven-plugin smile

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
