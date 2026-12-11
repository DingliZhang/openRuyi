# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           j2objc-annotations
Version:        3.0.0
Release:        %autorelease
Summary:        Annotations for the J2ObjC translator
License:        Apache-2.0
URL:            https://github.com/google/j2objc
VCS:            git:https://github.com/google/j2objc.git
#!RemoteAsset:  sha256:9ddded390f98ef08fb15fc268eb6cbe172e6009147d1e6f9cc9f07a8aaf9027a
Source0:        https://codeload.github.com/google/j2objc/tar.gz/refs/tags/%{version}#/j2objc-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -f annotations/pom.xml

BuildRequires:  maven-local

%description
Java annotations that provide information to the J2ObjC translator about
how to generate Objective-C from Java code.

%prep
%autosetup -n j2objc-%{version}
%pom_xpath_set pom:project/pom:version %{version} annotations
%pom_remove_plugin :maven-gpg-plugin annotations
%pom_remove_plugin :maven-javadoc-plugin annotations
%pom_remove_plugin :maven-source-plugin annotations

%check
jar tf annotations/target/j2objc-annotations-%{version}.jar > annotation-contents
grep -Fx 'com/google/j2objc/annotations/Weak.class' annotation-contents
grep -Fx 'META-INF/versions/9/module-info.class' annotation-contents

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
