# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Match the STARR compiler selected in the Scala release's versions.properties.
%global starr_version 2.12.21-M2
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           scala212-bootstrap
Version:        2.12.21~m2
Release:        %autorelease
Summary:        Bootstrap compiler for Scala 2.12
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:ef447f27a6e70cb1e48c0e49e701e36cae219ee49721d3b8c3712b8e851ef796
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{starr_version}.tar.gz#/scala-%{starr_version}-source.tar.gz
# Use the Aliyun Maven Central mirror for the upstream bootstrap JARs.
#!RemoteAsset:  sha256:628c39e28987dd5bae09ef24b10aea46e5c9fa1f8b4eb6c883e859b03e33df23
Source1:        %{maven_central_mirror}/org/scala-lang/scala-compiler/%{starr_version}/scala-compiler-%{starr_version}.jar
#!RemoteAsset:  sha256:1bcd0589ae3f0bb5b1cd345e00c9905601d48eb8902a9aaf70ed2c4c15790a75
Source2:        %{maven_central_mirror}/org/scala-lang/scala-library/%{starr_version}/scala-library-%{starr_version}.jar
#!RemoteAsset:  sha256:18f2478299567ae5f33d5510c08aaa0ecdd64343c2276035c2f4f6c1b3a42108
Source3:        %{maven_central_mirror}/org/scala-lang/scala-reflect/%{starr_version}/scala-reflect-%{starr_version}.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel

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
%{_prefix}/lib64/jvm/java-25-openjdk/bin/java -cp "%{buildroot}%{_libexecdir}/%{name}/*" \
    scala.tools.nsc.Main -version > compiler-version.txt 2>&1
grep -F '%{starr_version}' compiler-version.txt

%files
%license LICENSE NOTICE doc/LICENSE.md doc/licenses/
%{_libexecdir}/%{name}/

%changelog
%autochangelog
