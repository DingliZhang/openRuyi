# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json-simple
Version:        1.1.1
Release:        %autorelease
Summary:        Lightweight JSON parser and writer for the org.json.simple API
License:        Apache-2.0
URL:            https://github.com/fangyidong/json-simple
VCS:            git:https://github.com/fangyidong/json-simple.git
#!RemoteAsset:  sha256:d1e45020d3d08855d8b393c6e6c4457931cf2c98c0c61f2b77f8bfb8348e7a1d
Source0:        https://codeload.github.com/fangyidong/json-simple/tar.gz/refs/tags/tag_release_1_1_1#/json-simple-tag_release_1_1_1.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
JSON.simple provides the org.json.simple parser, streaming writer,
and collection-based object and array representations used by HttpFS.

%prep
%autosetup -n json-simple-tag_release_1_1_1
# The release POM exposes JUnit as a compile dependency of the parser.
%pom_remove_dep junit:junit
%pom_xpath_set pom:configuration/pom:source 8
%pom_xpath_set pom:configuration/pom:target 8

sed -i 's/\r$//' AUTHORS.txt ChangeLog.txt README.txt

%files -f .mfiles
%doc AUTHORS.txt ChangeLog.txt README.txt
%license LICENSE.txt

%changelog
%autochangelog
