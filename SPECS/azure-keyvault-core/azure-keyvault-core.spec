# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           azure-keyvault-core
Version:        1.2.6
Release:        %autorelease
Summary:        Key management interfaces for the Azure Java SDK
License:        MIT
URL:            https://github.com/Azure/azure-sdk-for-java
VCS:            git:https://github.com/Azure/azure-sdk-for-java.git
# This SDK module has three source files. Fetch only its sources and POM
# from the matching SDK tag, with the Key Vault documentation and license.
#!RemoteAsset:  sha256:feb2118c92dcdaa3940b8576ed261993c436f99d97b2c4735e8dd90ba25c5bb1
Source0:        https://raw.githubusercontent.com/Azure/azure-sdk-for-java/%{name}_%{version}/sdk/keyvault/microsoft-azure-keyvault-core/pom.xml
#!RemoteAsset:  sha256:13b3eeca8971e1462c5454d46d3e6b4dfc5aa4e4894a1cdf95e9b0746702e94d
Source1:        https://raw.githubusercontent.com/Azure/azure-sdk-for-java/%{name}_%{version}/sdk/keyvault/microsoft-azure-keyvault-core/src/main/java/com/microsoft/azure/keyvault/core/IKey.java
#!RemoteAsset:  sha256:a4bbbcb4381c7e97655548835566858c11b9ffcd26d46f065cc973425d1724a0
Source2:        https://raw.githubusercontent.com/Azure/azure-sdk-for-java/%{name}_%{version}/sdk/keyvault/microsoft-azure-keyvault-core/src/main/java/com/microsoft/azure/keyvault/core/IKeyResolver.java
#!RemoteAsset:  sha256:c588cf993a9a0c596c3a980551784710f1a759d4474e8115c7192c24b8d34904
Source3:        https://raw.githubusercontent.com/Azure/azure-sdk-for-java/%{name}_%{version}/sdk/keyvault/microsoft-azure-keyvault-core/src/main/java/com/microsoft/azure/keyvault/core/package-info.java
#!RemoteAsset:  sha256:27ebda9d51f0a56b7e281ccd8230a27236dcb51c05f64b07869ecf6e965d68b0
Source4:        https://raw.githubusercontent.com/Azure/azure-sdk-for-java/%{name}_%{version}/sdk/keyvault/LICENSE
#!RemoteAsset:  sha256:39526f39d9c108683034f1dbd75b6395d3bd4299409f00594726f78aae2d7ae4
Source5:        https://raw.githubusercontent.com/Azure/azure-sdk-for-java/%{name}_%{version}/sdk/keyvault/README.md
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
The Key Vault core interfaces allow storage clients to resolve keys, sign
data and perform encryption operations without a particular vault backend.

%prep
%autosetup -c -T
cp -p %{SOURCE0} %{SOURCE4} %{SOURCE5} .
dest=src/main/java/com/microsoft/azure/keyvault/core
mkdir -p "$dest"
cp -p %{SOURCE1} %{SOURCE2} %{SOURCE3} "$dest/"
%pom_remove_parent

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
