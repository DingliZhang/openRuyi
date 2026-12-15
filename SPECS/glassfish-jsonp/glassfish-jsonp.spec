# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           glassfish-jsonp
Version:        1.1.4
Release:        %autorelease
Summary:        GlassFish reference implementation of Java JSON Processing
License:        CDDL-1.1 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/javaee/jsonp
VCS:            git:https://github.com/javaee/jsonp.git
#!RemoteAsset:  sha256:b8fb15036a952a16beef10e85dc0bb5fac1b6d9ae77d75f06d970403614726af
Source0:        https://codeload.github.com/javaee/jsonp/tar.gz/refs/tags/%{version}-RELEASE#/jsonp-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DspecMode=javaee

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.java:jvnet-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
GlassFish JSON Processing implements JSR 374 for Java EE applications. It
includes the javax.json API and its streaming and object model provider.

%prep
%autosetup -n jsonp-%{version}-RELEASE
%pom_xpath_remove "pom:modules/pom:module[.!='api' and .!='impl']"
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin . api impl
%pom_remove_plugin :maven-javadoc-plugin api impl
# These executions only combine API and implementation sources for publication.
%pom_remove_plugin :maven-resources-plugin impl
%pom_remove_plugin :maven-dependency-plugin impl
%pom_remove_plugin :maven-jar-plugin impl

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
