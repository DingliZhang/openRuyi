# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           azure-keyvault-core
Version:        1.0.0
Release:        %autorelease
Summary:        Key management interfaces for the Azure Java SDK
License:        MIT
URL:            https://github.com/Azure/azure-keyvault-java
VCS:            git:https://github.com/Azure/azure-keyvault-java.git
#!RemoteAsset:  sha256:0ddad8c840e35b58eeebd79cfebef67fcdd0b41279c111263975eb83ed8d1cc4
Source0:        https://codeload.github.com/Azure/azure-keyvault-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :azure-keyvault-core
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
The Key Vault core interfaces allow storage clients to resolve keys, sign
data and perform encryption operations without a particular vault backend.

%prep
%autosetup -n azure-keyvault-java-%{version}
# The system compiler supports Java 8 as its oldest target.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8 . azure-keyvault-core
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8 . azure-keyvault-core
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-javadoc-plugin . azure-keyvault-core

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
