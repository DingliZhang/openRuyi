# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# These RPMs contain POMs only. Declare external parent POMs explicitly;
# each inheriting project declares the Maven plugins used in its build.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           maven-parent-24
Version:        24
Release:        %autorelease
Summary:        Apache Maven project parent POM, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/maven/
VCS:            git:https://github.com/apache/maven-parent.git
#!RemoteAsset:  sha256:e54ff364745e6934fd5e2b7ec4fa392281e7cdea8b80075f55e29dd2e02c5fd6
Source0:        https://archive.apache.org/dist/maven/pom/maven-parent-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:14)
BuildRequires:  unzip
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:14)

%description
The Apache Maven parent POM provides the Maven build settings shared by
projects using release 24.

%prep
%autosetup -n maven-parent-%{version}

%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']"
%mvn_compat_version org.apache.maven:maven-parent %{version}

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
