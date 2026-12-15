# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 3.1.1

Name:           jakarta-validation-api
Version:        2.0.2
Release:        %autorelease
Summary:        Bean Validation API for Java applications
License:        Apache-2.0
URL:            https://github.com/jakartaee/validation
VCS:            git:https://github.com/jakartaee/validation.git
#!RemoteAsset:  sha256:e30dffe7af09f17b581bbee6de408ab5a61f95456f022bb8e85f58de57799463
Source0:        https://codeload.github.com/jakartaee/validation/tar.gz/refs/tags/%{version}#/validation-%{version}.tar.gz
#!RemoteAsset:  sha256:d695faad2efaf7c9b42addefc1953cae6d752e71973efe66d790bf8d33693103
Source1:        https://codeload.github.com/jakartaee/validation/tar.gz/refs/tags/%{jakarta_version}#/validation-%{jakarta_version}.tar.gz
Source2:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
Bean Validation defines constraints for Java objects, method parameters
and return values. This API provides the javax.validation interfaces
and annotations used by Jakarta Bean Validation 2 applications.

%global javax_version %{version}

%package -n jakarta-validation-api3
Version:        %{jakarta_version}
Summary:        Jakarta Validation API for the jakarta.validation namespace

%description -n jakarta-validation-api3
Jakarta Validation 3 provides the jakarta.validation interfaces and
annotations for declaring constraints on Java objects and methods.

%prep
%autosetup -c -a 1
mv validation-%{javax_version} javax
mv validation-%{jakarta_version} jakarta
cp %{SOURCE2} pom.xml
%pom_remove_plugin :license-maven-plugin javax jakarta
%pom_remove_plugin :maven-javadoc-plugin javax jakarta
%pom_remove_plugin :maven-source-plugin javax jakarta

# Keep the javax API at the default coordinates for Jersey 2 and Hive.
%mvn_package :validation-reactor __noinstall
%mvn_alias jakarta.validation:jakarta.validation-api:*::%{javax_version} javax.validation:validation-api
%mvn_compat_version jakarta.validation:jakarta.validation-api:*::%{jakarta_version} 3 %{jakarta_version}
%mvn_package jakarta.validation:jakarta.validation-api:*::%{jakarta_version} jakarta

%files -n jakarta-validation-api3 -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/license.txt jakarta/NOTICE.md

%files -f .mfiles
%doc javax/README.md
%license javax/license.txt javax/NOTICE.md

%changelog
%autochangelog
