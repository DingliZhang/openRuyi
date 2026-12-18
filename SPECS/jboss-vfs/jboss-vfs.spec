# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-vfs
Version:        3.3.2.Final
Release:        %autorelease
Summary:        Virtual file system for Java applications
License:        Apache-2.0
URL:            https://github.com/wildfly/jboss-vfs
VCS:            git:https://github.com/wildfly/jboss-vfs.git
#!RemoteAsset:  sha256:6b0dd9e80f3f9f5d9731ec58b61ab594cc23194f13c4ce079032d81bf7896c0c
Source0:        https://codeload.github.com/wildfly/jboss-vfs/tar.gz/refs/tags/%{version}#/jboss-vfs-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JBoss VFS gives Java applications a consistent way to browse directories,
files and nested archives using virtual file objects.

%prep
%autosetup
%pom_remove_plugin :maven-checkstyle-plugin
%pom_add_plugin :maven-compiler-plugin . '
    <configuration>
        <annotationProcessors>
            <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
        </annotationProcessors>
    </configuration>'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
