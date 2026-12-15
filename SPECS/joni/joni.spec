# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           joni
Version:        2.2.1
Release:        %autorelease
Summary:        Java implementation of the Oniguruma regular expression engine
License:        MIT
URL:            https://github.com/jruby/joni
VCS:            git:https://github.com/jruby/joni.git
#!RemoteAsset:  sha256:fb0406aaf1e6120ee5eec6a29de2be08cec0bb2576b0fcb1a3bb7208d1bd9844
Source0:        https://codeload.github.com/jruby/joni/tar.gz/refs/tags/joni-%{version}#/joni-joni-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Joni matches regular expressions against byte arrays using the character
encodings supplied by JCodings. It supports multiple regular expression
syntaxes and Unicode character properties.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The WebDAV wagon and release attachments are for upstream publishing.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit
# The checked-in manifest still contains an older implementation version.
sed -i 's/^Implementation-Version:.*/Implementation-Version: %{version}/' MANIFEST.MF
# JDK 25 no longer accepts the Java 7 source and target levels.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 1.8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 1.8

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
