# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-bridger
Version:        1.8
Release:        %autorelease
Summary:        Maven plugin for generating Java bridge methods
# Both implementation classes and the POM carry LGPL notices.
License:        LGPL-2.1-or-later
URL:            https://github.com/dmlloyd/bridger
VCS:            git:https://github.com/dmlloyd/bridger.git
#!RemoteAsset:  sha256:88fcc80af0cfdd1de835cff3361564bd0e313eeaa6e112f3893cd266f2be0c70
Source0:        https://codeload.github.com/dmlloyd/bridger/tar.gz/refs/tags/%{version}#/bridger-%{version}.tar.gz
#!RemoteAsset:  sha256:20e50fe7aae3e56378ebf0417d9de904f55a0e61e4df315333e632a4d3555d95
Source1:        https://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
Bridger generates synthetic bridge methods from specially named Java
methods to retain binary compatibility when return types change.

%prep
%autosetup -n bridger-%{version}
cp -p %{SOURCE1} lgpl-2.1.txt
# The transform goal only uses Maven's plugin API, Plexus and ASM.
%pom_remove_dep org.apache.maven:maven-project
%pom_remove_dep org.apache.maven:maven-settings
%pom_remove_dep org.apache.maven.shared:maven-filtering
%pom_xpath_inject 'pom:dependency[pom:artifactId="maven-plugin-api"]' '<scope>provided</scope>'
# Keep the plugin tools on the distribution ASM version.
%pom_xpath_remove 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-plugin-plugin"]/pom:dependencies'
%pom_xpath_remove '//pom:skipErrorNoDescriptorsFound'

%files -f .mfiles
%doc README.md
%license LICENSE lgpl-2.1.txt

%changelog
%autochangelog
