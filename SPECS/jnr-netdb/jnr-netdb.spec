# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-netdb
Version:        1.2.0
Release:        %autorelease
Summary:        Java access to network service and protocol databases
License:        Apache-2.0
URL:            https://github.com/jnr/jnr-netdb
VCS:            git:https://github.com/jnr/jnr-netdb.git
#!RemoteAsset:  sha256:b48a0896d24328fabe466f4a6db81c24a15a879192f51a04bd6a7f6ea980832e
Source0:        https://codeload.github.com/jnr/jnr-netdb/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR NetDB looks up network services and protocols by name or number. It
supports native lookups and a fallback parser for local database files.

%prep
%autosetup -n %{name}-%{name}-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README
%license LICENSE LICENSE-2.0.txt

%changelog
%autochangelog
