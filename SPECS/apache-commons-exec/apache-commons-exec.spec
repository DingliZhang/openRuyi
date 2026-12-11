# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-exec
Version:        1.4.0
Release:        %autorelease
Summary:        Java library for executing external processes
License:        Apache-2.0
URL:            https://commons.apache.org/exec/
VCS:            git:https://github.com/apache/commons-exec.git
#!RemoteAsset:  sha256:6f97b2eda8a2a18704a197f5ab6623cb22d423480ce2b1f4a74871bb015daa60
Source0:        https://archive.apache.org/dist/commons/exec/source/commons-exec-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:65)
BuildRequires:  mvn(org.junit-pioneer:junit-pioneer)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Apache Commons Exec provides process execution, input and output handling,
and a watchdog for limiting the running time of subprocesses.

%prep
%autosetup -n commons-exec-%{version}-src
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-scm-publish-plugin

%check
jar tf target/commons-exec-%{version}.jar | grep -Fx 'org/apache/commons/exec/DefaultExecutor.class'

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
