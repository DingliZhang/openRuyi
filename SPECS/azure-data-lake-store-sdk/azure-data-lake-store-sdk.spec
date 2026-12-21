# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           azure-data-lake-store-sdk
Version:        2.3.10
Release:        %autorelease
Summary:        Java SDK for Azure Data Lake Storage Gen1
License:        MIT
URL:            https://github.com/Azure/azure-data-lake-store-java
VCS:            git:https://github.com/Azure/azure-data-lake-store-java.git
#!RemoteAsset:  sha256:08a18a504739986d51fa40b2f2fdb16c89c236532fd0e1f8105163c83a9217d3
Source0:        https://codeload.github.com/Azure/azure-data-lake-store-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.wildfly.openssl:wildfly-openssl-java)

%description
This library provides file operations and authentication for applications
using Azure Data Lake Storage Gen1.

%prep
%autosetup -n azure-data-lake-store-java-%{version}
# The system compiler supports Java 8 as its oldest target.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
# The distribution builds the Java provider and its JNI library together.
%pom_change_dep org.wildfly.openssl:wildfly-openssl org.wildfly.openssl:wildfly-openssl-java:any

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
