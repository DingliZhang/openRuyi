# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-plugin-tools
Version:        3.9.0
Release:        %autorelease
Summary:        Tools for generating Maven plugin descriptors
License:        Apache-2.0
URL:            https://maven.apache.org/plugin-tools/
VCS:            git:https://github.com/apache/maven-plugin-tools.git
#!RemoteAsset:  sha256:cd6aecc881ea3cc28d8d31f1db42d84dc124672dd2d98c0758fd879f5d77c982
Source0:        https://archive.apache.org/dist/maven/plugin-tools/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

# Seed the annotation artifact for the plugin-test and descriptor generator
# dependency cycle. The release reactor is retained in the source tree.
BuildOption(build):  -j -- -pl :maven-plugin-annotations -am

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:39)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  unzip

%description
Maven Plugin Tools generates plugin descriptors from Mojo annotations
and source metadata. This candidate build supplies the core annotation
module used by Maven plugin projects.

%prep
%autosetup

%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin

%check
jar tf maven-plugin-annotations/target/maven-plugin-annotations-%{version}.jar > maven-plugin-annotations/target/jar-contents
grep -Fx 'org/apache/maven/plugins/annotations/Mojo.class' maven-plugin-annotations/target/jar-contents
grep -Fx 'org/apache/maven/plugins/annotations/Parameter.class' maven-plugin-annotations/target/jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
