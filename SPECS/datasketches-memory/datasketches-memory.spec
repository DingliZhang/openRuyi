# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datasketches-memory
Version:        7.0.0
Release:        %autorelease
Summary:        Memory access library for Apache DataSketches
License:        Apache-2.0
URL:            https://datasketches.apache.org/
VCS:            git:https://github.com/apache/datasketches-memory.git
#!RemoteAsset:  sha256:49e109d05e5b3100d33a2eaadc3b240cae5f2ffa69b677581f09cfa019225c81
Source0:        https://archive.apache.org/dist/datasketches/memory/%{version}/%{name}-%{version}-src.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  unzip

%description
Apache DataSketches Memory provides read and write access to primitive
arrays, byte buffers and off-heap memory for Java 17, 21 and 25.

%prep
%autosetup
# The Java 11 module uses JDK internals unavailable in later releases.
%pom_disable_module datasketches-memory-java11
module=datasketches-memory-java17_25
%pom_remove_plugin :maven-toolchains-plugin . "$module"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :git-commit-id-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :jacoco-maven-plugin "$module"
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='add-test-source']" "$module"
%pom_remove_dep :testng "$module"
%pom_remove_dep :zero-allocation-hashing "$module"
%pom_remove_dep :slf4j-simple "$module"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
