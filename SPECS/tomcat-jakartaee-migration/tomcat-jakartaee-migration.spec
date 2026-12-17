# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tomcat-jakartaee-migration
Version:        1.0.13
Release:        %autorelease
Summary:        Apache Tomcat migration tool for Jakarta EE
License:        Apache-2.0 AND EPL-2.0
URL:            https://tomcat.apache.org/
VCS:            git:https://github.com/apache/tomcat-jakartaee-migration.git
#!RemoteAsset:  sha256:9e1edfdc8da963e4854a05126240dc613165e3e9bd882858cc7aa2b094287d10
Source0:        https://archive.apache.org/dist/tomcat/jakartaee-migration/v%{version}/source/jakartaee-migration-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.bcel:bcel)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache:apache:pom:40)
BuildRequires:  mvn(org.eclipse.platform:org.eclipse.osgi)

%description
The Apache Tomcat migration tool converts Java EE 8 applications to
Jakarta EE 9. It offers a command-line converter, an Ant task and a
library for automatic conversion during deployment in Tomcat.

%prep
%autosetup -n jakartaee-migration-%{version}
# Skip upstream release archives, documentation and test reports.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin

# Tomcat loads the relocated library outside application class loaders.
%mvn_package :jakartaee-migration:jar:shaded: __default
%mvn_file :jakartaee-migration:jar:shaded: %{name}/jakartaee-migration-shaded

%install -a
%jpackage_script org.apache.tomcat.jakartaee.MigrationCLI "" "" %{name}/jakartaee-migration-shaded jakartaee-migration

%files -f .mfiles
%doc CHANGES.md README.md
%license LICENSE.txt NOTICE.txt
%{_bindir}/jakartaee-migration

%changelog
%autochangelog
