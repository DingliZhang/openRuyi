# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           latencyutils
Version:        2.0.3
Release:        %autorelease
Summary:        Java latency recording and reporting utilities
License:        CC0-1.0 OR BSD-2-Clause
URL:            https://github.com/LatencyUtils/LatencyUtils
VCS:            git:https://github.com/LatencyUtils/LatencyUtils.git
#!RemoteAsset:  sha256:c09abebaea9aac3600e9b3be29363fecc1e480b796bd80d24148fdfbcac0bc36
Source0:        https://codeload.github.com/LatencyUtils/LatencyUtils/tar.gz/refs/tags/LatencyUtils-%{version}#/LatencyUtils-LatencyUtils-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
LatencyUtils records latency measurements, detects pauses and
estimates missing observations in the resulting histograms.

%prep
%autosetup -n LatencyUtils-LatencyUtils-%{version}
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
