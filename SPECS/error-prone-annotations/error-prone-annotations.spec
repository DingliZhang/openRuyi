# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           error-prone-annotations
Version:        2.36.0
Release:        %autorelease
Summary:        Annotations for Error Prone static analysis
License:        Apache-2.0
URL:            https://errorprone.info/
VCS:            git:https://github.com/google/error-prone.git
#!RemoteAsset:  sha256:086fdd7c6d43964f6330c797bc08f39f0921a3fcef43b88dcd79c9906d920ddb
Source0:        https://codeload.github.com/google/error-prone/tar.gz/refs/tags/v%{version}#/error-prone-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -pl :error_prone_annotations -am

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(junit:junit)

%description
Annotations that help Error Prone identify and report misuse of Java APIs.

%prep
%autosetup -n error-prone-%{version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-toolchains-plugin
# Surefire uses the build JDK directly on the distribution toolchain.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:jdkToolchain"
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-site-plugin
# Maven reads extensions before applying -pl. Only core uses this one to
# select protoc, which the annotations reactor does not run.
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" core

%check
jar tf annotations/target/error_prone_annotations-%{version}.jar > annotation-contents
grep -Fx 'com/google/errorprone/annotations/CheckReturnValue.class' annotation-contents
grep -Fx 'META-INF/versions/9/module-info.class' annotation-contents

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
