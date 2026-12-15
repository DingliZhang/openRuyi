# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-ejb-api
Version:        3.2.6
Release:        %autorelease
Summary:        Enterprise Beans API for Java EE
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/enterprise-beans
VCS:            git:https://github.com/jakartaee/enterprise-beans.git
#!RemoteAsset:  sha256:7ce5084f75740e1e50b39f60dbd0b84dcf7354514bd8a2650241f38760da3203
Source0:        https://codeload.github.com/jakartaee/enterprise-beans/tar.gz/refs/tags/%{version}-RELEASE#/enterprise-beans-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires:  mvn(jakarta.xml.rpc:jakarta.xml.rpc-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Enterprise Beans supplies the javax.ejb interfaces and annotations
used to define, deploy and invoke transactional enterprise beans.

%prep
%autosetup -n enterprise-beans-%{version}-RELEASE
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :nexus-staging-maven-plugin api
%pom_remove_plugin :glassfishbuild-maven-plugin api
%pom_remove_plugin :maven-remote-resources-plugin api
# Use the packaged XML RPC API for SessionContext and avoid duplicate handler classes.
%pom_xpath_remove "pom:dependency[pom:artifactId='jakarta.xml.rpc-api']/pom:optional" api
%pom_xpath_remove pom:Embed-Dependency api
%pom_xpath_set pom:Export-Package 'javax.ejb.*' api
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
