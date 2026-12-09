# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Match the STARR compiler selected in the Scala release's versions.properties.
%global starr_version 2.12.20-M1
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           scala212-bootstrap
Version:        2.12.20~M1
Release:        %autorelease
Summary:        Bootstrap compiler for Scala 2.12
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:5900da3f2419e3f195ef7de6cb55bd8e05bcb18a8a73bd52fc1197172565516d
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{starr_version}.tar.gz#/scala-%{starr_version}-source.tar.gz
# Use the Aliyun Maven Central mirror for the upstream bootstrap JARs.
#!RemoteAsset:  sha256:457c76a10efbd60db561a3c4a7a37ddb6623eb96c0307c4afb32cd025c596e7c
Source1:        %{maven_central_mirror}/org/scala-lang/scala-compiler/%{starr_version}/scala-compiler-%{starr_version}.jar
#!RemoteAsset:  sha256:9847fca56ff4cfb2e04860b6e0816c9aa51c2555cffa00534d3dbb97bf631b2b
Source2:        %{maven_central_mirror}/org/scala-lang/scala-library/%{starr_version}/scala-library-%{starr_version}.jar
#!RemoteAsset:  sha256:0a8d1710b56dee245a7243d98b4dce925c2dfc03e24594cc32f9dc45868b3a55
Source3:        %{maven_central_mirror}/org/scala-lang/scala-reflect/%{starr_version}/scala-reflect-%{starr_version}.jar
BuildArch:      noarch

BuildRequires:  java-17-openjdk-devel

Requires:       java-headless

%description
The upstream Scala STARR compiler, library, and reflection JARs used to
compile the first Scala 2.12 RPMs from source.

%prep
%autosetup -n scala-%{starr_version}

%build
# The compiler JARs are the upstream bootstrap inputs.

%install
install -dm 0755 %{buildroot}%{_libexecdir}/%{name}
install -pm 0644 %{SOURCE1} %{buildroot}%{_libexecdir}/%{name}/scala-compiler.jar
install -pm 0644 %{SOURCE2} %{buildroot}%{_libexecdir}/%{name}/scala-library.jar
install -pm 0644 %{SOURCE3} %{buildroot}%{_libexecdir}/%{name}/scala-reflect.jar

%check
%{_prefix}/lib64/jvm/java-17-openjdk/bin/java -cp "%{buildroot}%{_libexecdir}/%{name}/*" \
    scala.tools.nsc.Main -version > compiler-version.txt 2>&1
grep -F '%{starr_version}' compiler-version.txt

%files
%license LICENSE NOTICE doc/LICENSE.md doc/licenses/
%{_libexecdir}/%{name}/

%changelog
%autochangelog
