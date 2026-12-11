# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-parent-31
Version:        31
Release:        %autorelease
Summary:        Apache Software Foundation parent POM, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/asf/
VCS:            git:https://github.com/apache/maven-apache-parent.git
#!RemoteAsset:  sha256:7e6c4d0bbc384f6e3ad479aa95676d865c7f97778e362e386ad9aa03239644a8
Source0:        https://archive.apache.org/dist/maven/pom/apache-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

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
%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-remote-resources-plugin']"
%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']"
%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-site-plugin']"
%mvn_compat_version org.apache:apache %{version}

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
