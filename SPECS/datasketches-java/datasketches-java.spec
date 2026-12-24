# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datasketches-java
Version:        8.0.0
Release:        %autorelease
Summary:        Apache DataSketches streaming algorithms for Java
License:        Apache-2.0
URL:            https://datasketches.apache.org/
VCS:            git:https://github.com/apache/datasketches-java.git
#!RemoteAsset:  sha256:d992a9c42cbb2f7431b4e613a57ff2e3fddda3b03d726f1f807af7dc8454fb8b
Source0:        https://codeload.github.com/apache/datasketches-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# Memory 7 supports multiple Java releases through its public region API.
Patch2000:      2000-support-datasketches-memory-7.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=22

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.datasketches:datasketches-memory-java17_25)

%description
Apache DataSketches provides compact data structures for estimating
distinct counts, frequencies and quantiles in streaming data.

%prep
%autosetup -p1 -n datasketches-java-%{version}
%pom_remove_parent
# JDK 22 finalized the foreign memory API. No preview flags are needed.
%pom_remove_plugin :maven-toolchains-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:compilerArgs"
# Memory 7 publishes separate artifacts for Java 11 and Java 17 through 25.
%pom_change_dep :datasketches-memory :datasketches-memory-java17_25:any
%pom_xpath_remove pom:properties/pom:datasketches-memory.version
%pom_remove_dep :testng
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :git-commit-id-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
