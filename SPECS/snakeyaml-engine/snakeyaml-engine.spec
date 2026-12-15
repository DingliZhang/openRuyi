# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           snakeyaml-engine
Version:        2.10
Release:        %autorelease
Summary:        YAML 1.2 parser and emitter for Java
License:        Apache-2.0
URL:            https://bitbucket.org/snakeyaml/snakeyaml-engine
VCS:            git:https://github.com/snakeyaml/snakeyaml-engine.git
#!RemoteAsset:  sha256:7cf037bcfb25547a7b2b486843f03fde505cacd6328338e62093c995823a1420
Source0:        https://codeload.github.com/snakeyaml/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)

%description
SnakeYAML Engine reads and writes YAML 1.2 documents. Its Java API
supports custom schemas, low-level events and node representations.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_xpath_remove "pom:dependency[pom:scope='test']"
# Surefire resolves the test engine even when Maven skips the tests.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:dependencies"
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :jmh-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
