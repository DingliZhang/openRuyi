# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           icu4j
Version:        79.1
Release:        %autorelease
Summary:        International Components for Unicode for Java
License:        Unicode-3.0
URL:            https://icu.unicode.org/
VCS:            git:https://github.com/unicode-org/icu.git
#!RemoteAsset:  sha256:195b1dbb083321cc097e8cf88eca73de34fb41418f091748f7b6a829a4d40f1d
Source0:        https://codeload.github.com/unicode-org/icu/tar.gz/refs/tags/release-%{version}#/icu-release-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(pl.pragmatists:JUnitParams)

%description
ICU4J supplies Unicode text processing, collation, transliteration, locale
data and formatting services for Java applications.

%package charset
Summary:        Additional character set converters for ICU4J

%description charset
The ICU4J charset provider supplies Java NIO converters for additional
character encodings.

%prep
%autosetup -n icu-release-%{version}
%pom_disable_module demos icu4j
%pom_disable_module samples icu4j
%pom_disable_module build icu4j/tools
%pom_disable_module misc icu4j/tools
%pom_disable_module pmd icu4j/tools
%pom_disable_module errorprone_report icu4j/tools
%pom_disable_module perf-tests icu4j
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin -r :flatten-maven-plugin

%build -p
%mvn_package :icu4j-charset charset

%files -f .mfiles
%doc icu4j/readme.html icu4j/APIChangeReport.html
%license LICENSE

%files charset -f .mfiles-charset
%license LICENSE

%changelog
%autochangelog
