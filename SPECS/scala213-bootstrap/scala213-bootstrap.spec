# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Match the STARR compiler selected in the Scala release's versions.properties.
%global starr_version 2.13.17
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           scala213-bootstrap
Version:        2.13.17
Release:        %autorelease
Summary:        Bootstrap compiler for Scala 2.13
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:881a650436da42bb9fc401973d9041f3061eddfb75dd978f0749f738fa9ff74c
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{starr_version}.tar.gz#/scala-%{starr_version}-source.tar.gz
# Use the Aliyun Maven Central mirror for the upstream bootstrap JARs.
#!RemoteAsset:  sha256:073ab364dc902519719bd6b9463562128abc5881d2a2e4b7a5e2d04cdd7bc025
Source1:        %{maven_central_mirror}/org/scala-lang/scala-compiler/%{starr_version}/scala-compiler-%{starr_version}.jar
#!RemoteAsset:  sha256:b7822c4225243215f185925724a6edff92cf18777a136cc738276c4446fac76c
Source2:        %{maven_central_mirror}/org/scala-lang/scala-library/%{starr_version}/scala-library-%{starr_version}.jar
#!RemoteAsset:  sha256:734533897bcfabe7a6e7fa09dbee165b257b0396e14e8a57c75111db8e04bb98
Source3:        %{maven_central_mirror}/org/scala-lang/scala-reflect/%{starr_version}/scala-reflect-%{starr_version}.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel

Requires:       java-headless

%description
The upstream Scala STARR compiler, library, and reflection JARs used to
compile the first Scala 2.13 RPMs from source.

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
