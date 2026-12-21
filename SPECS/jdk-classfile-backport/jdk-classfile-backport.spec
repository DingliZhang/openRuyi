# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdk-classfile-backport
Version:        28
Release:        %autorelease
Summary:        Backport of the Java Class-File API
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/smallrye/jdk-classfile-backport
VCS:            git:https://github.com/smallrye/jdk-classfile-backport.git
#!RemoteAsset:  sha256:625e0d9d1451277e205742caf249381e4b0b92250dc23f69261543a7fece1cf8
Source0:        https://codeload.github.com/smallrye/jdk-classfile-backport/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye:smallrye-build-parent:pom:)
BuildRequires:  mvn(io.smallrye:smallrye-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
# The SmallRye parent configures this processor for the compiler plugin.
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.junit:junit-bom:pom:6.1.3)

%description
This library lets applications on Java 17 read, generate and transform
class files with an API derived from the JDK Class-File API.

%prep
%autosetup

%files -f .mfiles
%doc README.md
%license COPYING.txt LICENSE.txt

%changelog
%autochangelog
