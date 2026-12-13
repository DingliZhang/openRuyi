# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json-simple-cliftonlabs
Version:        3.0.2
Release:        %autorelease
Summary:        JSON parser and serializer for Java
License:        Apache-2.0
URL:            https://github.com/cliftonlabs/json-simple
VCS:            git:https://github.com/cliftonlabs/json-simple.git
#!RemoteAsset:  sha256:c46cfd891cf79bdaa255d047a4604cd0608d3f8d04cfef4f16dec166587391e1
Source0:        https://codeload.github.com/cliftonlabs/json-simple/tar.gz/refs/tags/json-simple-%{version}#/json-simple-%{version}.tar.gz
# Use the distribution compiler and run JFlex directly on the grammar.
Patch2000:      2000-use-offline-maven-toolchain.patch
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  javapackages-bootstrap

# Use only the JFlex tool from bootstrap, and run Maven with the system plugins.
%undefine jpb_env

%description
CliftonLabs JSON Simple reads, writes, and manipulates JSON values in Java.
It supports streaming input and decimal values without a large runtime.

%prep
%autosetup -N -n json-simple-json-simple-%{version}
sed -i 's/\r$//' pom.xml
%autopatch -p1
# JFlex 1.7 uses packed transition tables and removed the legacy table switch.
sed -i '/^%%table/d' src/main/lex/jsonstrict.lex
%{_libexecdir}/javapackages-bootstrap/jflex -d src/main/java/com/github/cliftonlabs/json_simple src/main/lex/jsonstrict.lex
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%doc README
%license LICENSE

%changelog
%autochangelog
