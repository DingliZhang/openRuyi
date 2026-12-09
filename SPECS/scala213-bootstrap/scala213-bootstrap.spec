# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Match the STARR compiler selected in the Scala release's versions.properties.
%global starr_version 2.13.17-M1
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           scala213-bootstrap
Version:        2.13.17~M1
Release:        %autorelease
Summary:        Bootstrap compiler for Scala 2.13
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:d484d2a4e77019f5ae0ea7012a7c57879ef00f2a95e3fabb2a07f344095f883e
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{starr_version}.tar.gz#/scala-%{starr_version}-source.tar.gz
# Use the Aliyun Maven Central mirror for the upstream bootstrap JARs.
#!RemoteAsset:  sha256:d17c7ba2f381baf053f603a8ca908b4c45fe2ef0e581fb865b836fe1f85503a9
Source1:        %{maven_central_mirror}/org/scala-lang/scala-compiler/%{starr_version}/scala-compiler-%{starr_version}.jar
#!RemoteAsset:  sha256:3fb3802cce87a27c2d27c515b70b2f02fa874b5c94b9a4ddc7759bd9956be7e2
Source2:        %{maven_central_mirror}/org/scala-lang/scala-library/%{starr_version}/scala-library-%{starr_version}.jar
#!RemoteAsset:  sha256:88fea3859ce72d63115b39dc7227c9ac9560137c59c19b825d2a2d376756e5cb
Source3:        %{maven_central_mirror}/org/scala-lang/scala-reflect/%{starr_version}/scala-reflect-%{starr_version}.jar
BuildArch:      noarch

BuildRequires:  java-17-openjdk-devel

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
%{_prefix}/lib64/jvm/java-17-openjdk/bin/java -cp "%{buildroot}%{_libexecdir}/%{name}/*" \
    scala.tools.nsc.Main -version > compiler-version.txt 2>&1
grep -F '%{starr_version}' compiler-version.txt

%files
%license LICENSE NOTICE doc/LICENSE.md doc/licenses/
%{_libexecdir}/%{name}/

%changelog
%autochangelog
