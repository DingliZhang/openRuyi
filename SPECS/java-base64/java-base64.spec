# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-base64
Version:        2.3.9
Release:        %autorelease
Summary:        Base64 encoder and decoder for Java
License:        LicenseRef-openRuyi-Public-Domain
URL:            https://github.com/omalley/base64
VCS:            git:https://github.com/omalley/base64.git
#!RemoteAsset:  sha256:6e5d50b6f20fab91dd71740aecb6700c45707d741d8a511965b29286b7a2de76
Source0:        https://codeload.github.com/omalley/base64/tar.gz/refs/tags/release-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:dc2a45bcd09053e6e00f8b603a9170cffdb418c055dd35ab6ebb09d5682d627b
Source1:        https://maven.aliyun.com/repository/central/net/iharder/base64/%{version}/base64-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
The iHarder Base64 library provides streaming and in-memory encoders and
decoders, including URL-safe and ordered alphabets.

%prep
%autosetup -n base64-release-%{version}
# The release tag contains the next development POM. Use the published POM
# for the Maven coordinate and the declaration of public domain status.
cp -p %{SOURCE1} pom.xml
sed -n '/<licenses>/,/<\/licenses>/p' pom.xml > PUBLIC-DOMAIN
# The system compiler supports Java 8 as its oldest target.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README
%license PUBLIC-DOMAIN

%changelog
%autochangelog
