# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-parent-37
Version:        37
Release:        %autorelease
Summary:        Apache Software Foundation parent POM, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/asf/
VCS:            git:https://github.com/apache/maven-apache-parent.git
#!RemoteAsset:  sha256:b764d1ee2ad137f729c95a01e8e3202a25eeb3ea650eda42143864454efd43a2
Source0:        https://archive.apache.org/dist/maven/pom/apache-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

# The docs subproject publishes the website. Package the parent POM.
BuildOption(build):  -j -- -N

BuildRequires:  maven-local
BuildRequires:  unzip
Requires:       javapackages-filesystem

%description
The Apache Software Foundation project parent POM provides common Maven
build settings. This version can be installed alongside other releases.

%prep
%autosetup -n apache-%{version}

# Offline candidate builds use the license and notice shipped in each
# source release until the remote resources plugin and bundles are built.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-remote-resources-plugin']"
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']"
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-site-plugin']"
%mvn_compat_version org.apache:apache %{version}

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
