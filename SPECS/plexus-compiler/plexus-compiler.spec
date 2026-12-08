# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-compiler
Version:        2.15.0
Release:        %autorelease
Summary:        Plexus compiler interfaces and javac integration
License:        MIT AND Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-compiler
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:e5be1b31d05c5aa0b1af73e0d8d7b2b0c1f4d92ae73c6eb6218275e4055e75cb
Source0:        %{fedora_source}/plexus-compiler.tar.zst/sha512/2b2df3737fdd5198d13b2d52b24e7b27bd032e1fafa7d1c6a0d20e618267c573be91de51777a955cb4f2019f58d7a6b7246fae40bfc098fa34956188279c106b/plexus-compiler.tar.zst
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
%autosetup -n downstream/plexus-compiler -p1

cp -p %{SOURCE1} .
# Keep the compiler API, manager, and javac implementation.
%pom_disable_module plexus-compiler-aspectj plexus-compilers
%pom_disable_module plexus-compiler-eclipse plexus-compilers
%pom_disable_module plexus-compiler-csharp plexus-compilers
%pom_disable_module plexus-compiler-javac-errorprone plexus-compilers
%pom_disable_module plexus-compiler-test
%pom_disable_module plexus-compiler-its
%pom_remove_dep -r :plexus-compiler-test
# These tests use the Maven 2 test harness omitted above.
find plexus-compilers/plexus-compiler-javac/src/test/java -type f -name '*.java' \
    -exec grep -Eq 'import .*AbstractCompilerTest|extends AbstractJavacCompilerTest' {} \; -delete
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-enforcer-plugin

# Keep the Jupiter dependencies that are available in the bootstrap repository.
%pom_remove_dep org.junit:junit-bom
%pom_add_dep_mgmt org.junit.jupiter:junit-jupiter-api:5.10.2
%pom_add_dep_mgmt org.junit.jupiter:junit-jupiter-params:5.10.2
%pom_add_dep_mgmt org.junit.jupiter:junit-jupiter-engine:5.10.2
%pom_remove_dep org.codehaus.plexus:plexus-xml plexus-compiler-manager
%pom_add_dep org.eclipse.sisu:org.eclipse.sisu.plexus:1.0.0:test plexus-compilers/plexus-compiler-javac
%pom_remove_dep -r commons-lang:commons-lang

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
