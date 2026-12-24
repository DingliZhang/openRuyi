# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-yetus
Version:        0.15.1
Release:        %autorelease
Summary:        Apache Yetus annotations for API audience and stability
License:        Apache-2.0
URL:            https://yetus.apache.org/
VCS:            git:https://github.com/apache/yetus.git
#!RemoteAsset:  sha256:2030b1a9d72e08232fa7ea2a1e0f397c27defc7a8c342cfcd77736911cbcb38b
Source0:        https://codeload.github.com/apache/yetus/tar.gz/refs/tags/rel/%{version}#/yetus-rel-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:27)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)

%description
Apache Yetus provides annotations to document which users an API is
intended for and how stable it is across releases.

%prep
%autosetup -n yetus-rel-%{version}
# The Maven model reader and pom macros expect the canonical POM namespace.
sed -i 's|xmlns="https://maven.apache.org/POM/|xmlns="http://maven.apache.org/POM/|' \
    pom.xml audience-annotations-component/{,audience-annotations/}pom.xml
%pom_xpath_set pom:parent/pom:version 27
# Build the Java annotations without the distribution and project tooling.
%pom_xpath_remove "pom:modules/pom:module[.!='audience-annotations-component']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-assembly-plugin audience-annotations-component/audience-annotations

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
