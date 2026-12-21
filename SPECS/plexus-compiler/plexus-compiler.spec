# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           plexus-compiler
Version:        2.20.0
Release:        %autorelease
Summary:        Plexus compiler interfaces and javac integration
License:        MIT AND Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-compiler
#!RemoteAsset:  sha256:f5dee6f0296472b3de78fc9e402cd6fc7311b65aec6ab91bd7887b904d90b634
Source0:        https://codeload.github.com/codehaus-plexus/plexus-compiler/tar.gz/refs/tags/plexus-compiler-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
Plexus compiler interfaces and javac integration.

%prep
%autosetup -n plexus-compiler-plexus-compiler-%{version}

cp -p %{SOURCE1} .
# Keep the compiler API, manager, and javac implementation.
%pom_disable_module plexus-compiler-aspectj plexus-compilers
%pom_disable_module plexus-compiler-eclipse plexus-compilers
%pom_disable_module plexus-compiler-csharp plexus-compilers
%pom_disable_module plexus-compiler-javac-errorprone plexus-compilers
%pom_disable_module plexus-compiler-test
%pom_disable_module plexus-compiler-its
%pom_remove_dep -r :plexus-compiler-test
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-enforcer-plugin

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
