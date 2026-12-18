# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           azure-storage
Version:        7.0.1
Release:        %autorelease
Summary:        Java client for Azure Storage
License:        Apache-2.0
URL:            https://github.com/Azure/azure-storage-java
VCS:            git:https://github.com/Azure/azure-storage-java.git
#!RemoteAsset:  sha256:c6da3ad419c86c2677e12884f0ea749e78323d3da2e2142b7485da32b1a7707a
Source0:        https://codeload.github.com/Azure/azure-storage-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.microsoft.azure:azure-keyvault-core)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Azure Storage SDK provides Java APIs for blobs, files, tables and
queues, including the authentication and encryption support used by Hadoop.

%prep
%autosetup -n azure-storage-java-%{version}
# The system compiler supports Java 8 as its oldest target.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
