# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-concurrency-api
Version:        1.1.2
Release:        %autorelease
Summary:        Concurrency Utilities for Java EE
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/concurrency
VCS:            git:https://github.com/jakartaee/concurrency.git
#!RemoteAsset:  sha256:d85dfba0913d5e7223d105659a8d5e4f12a5b7f2c8867f440ac21fd1756b1ed0
Source0:        https://codeload.github.com/jakartaee/concurrency/tar.gz/refs/tags/%{version}#/concurrency-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Concurrency supplies the javax.enterprise.concurrent interfaces
for managed executors, tasks and thread factories.

%prep
%autosetup -n concurrency-%{version}
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :maven-jxr-plugin api
%pom_remove_plugin :maven-checkstyle-plugin api

%pom_xpath_remove pom:useDefaultManifestFile api
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration" \
    '<archive><manifestFile>${project.build.outputDirectory}/META-INF/MANIFEST.MF</manifestFile></archive>' api
%pom_xpath_set pom:configuration/pom:source 8 api
%pom_xpath_set pom:configuration/pom:target 8 api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
