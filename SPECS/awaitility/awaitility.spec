# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           awaitility
Version:        4.2.2
Release:        %autorelease
Summary:        Java library for testing asynchronous operations
License:        Apache-2.0
URL:            https://github.com/awaitility/awaitility
VCS:            git:https://github.com/awaitility/awaitility.git
#!RemoteAsset:  sha256:2ecb408280e93254c0bb39652b09666888ce458ee6160bc3e41b1d7b8af0d18d
Source0:        https://codeload.github.com/awaitility/awaitility/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
Source1:        awaitility.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest)

%description
Awaitility provides a fluent Java API for waiting until asynchronous test
conditions hold.

%prep
%autosetup -n awaitility-awaitility-%{version}

# Keep the Java reactor, including its test support module.
%pom_remove_parent
%pom_disable_module awaitility-scala
%pom_disable_module awaitility-groovy
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_plugin :maven-jar-plugin awaitility
cp -p %{SOURCE1} awaitility/bundle.mf
%pom_add_plugin :maven-jar-plugin awaitility '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
# The test helper makes the AssertionError(String) constructor accessible.
%pom_add_plugin :maven-surefire-plugin:3.2.2 awaitility '<configuration><argLine>--add-opens=java.base/java.lang=ALL-UNNAMED</argLine></configuration>'
install -Dpm 0644 LICENSE awaitility/src/main/resources/META-INF/LICENSE

%mvn_package :awaitility-test-support __noinstall

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
