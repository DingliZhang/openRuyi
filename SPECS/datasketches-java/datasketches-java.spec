# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datasketches-java
Version:        6.2.0
Release:        %autorelease
Summary:        Apache DataSketches streaming algorithms for Java
License:        Apache-2.0
URL:            https://datasketches.apache.org/
VCS:            git:https://github.com/apache/datasketches-java.git
#!RemoteAsset:  sha256:a054366f6c218d8f1260e74da19718f608c5a45f5d67b4b7fa7db8d1c0580388
Source0:        https://archive.apache.org/dist/datasketches/java/%{version}/apache-%{name}-%{version}-src.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.datasketches:datasketches-memory-java17_25)
BuildRequires:  unzip

%description
Apache DataSketches provides compact data structures for estimating
distinct counts, frequencies and quantiles in streaming data.

%prep
%autosetup -n apache-%{name}-%{version}-src
%pom_remove_parent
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
