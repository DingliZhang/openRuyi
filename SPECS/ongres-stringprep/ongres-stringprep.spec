# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ongres-stringprep
Version:        2.4
Release:        %autorelease
Summary:        Java implementation of the Stringprep framework
License:        BSD-2-Clause
URL:            https://github.com/ongres/stringprep
VCS:            git:https://github.com/ongres/stringprep.git
#!RemoteAsset:  sha256:e6a2e075b15ada78ba9c9b9901af55b83196c7c9ebd57a62b396da425d7584de
Source0:        https://codeload.github.com/ongres/stringprep/tar.gz/refs/tags/%{version}#/stringprep-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Stringprep implements RFC 3454 for preparing internationalized strings.
This package includes the Nameprep and SASLprep profiles.

%prep
%autosetup -n stringprep-%{version}
# The only test dependency uses the system JUnit Jupiter release.
%pom_remove_dep org.junit:junit-bom parent
%pom_change_dep org.junit.jupiter:junit-jupiter org.junit.jupiter:junit-jupiter:any parent
%pom_remove_plugin :maven-enforcer-plugin parent
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-jar-plugin"]/pom:configuration/pom:archive' '
  <manifestEntries>
    <Multi-Release>true</Multi-Release>
  </manifestEntries>' parent

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE

%changelog
%autochangelog
