# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-enxio
Version:        0.32.17
Release:        %autorelease
Summary:        Native channels and selectors for Java NIO
License:        Apache-2.0
URL:            https://github.com/jnr/jnr-enxio
VCS:            git:https://github.com/jnr/jnr-enxio.git
#!RemoteAsset:  sha256:0331b9943b496fa894952484f89c8a4e84f9c4b0647d96edaaba955173c00cb0
Source0:        https://codeload.github.com/jnr/jnr-enxio/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.jnr:jnr-constants)
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR Enxio wraps native file descriptors as Java NIO channels and
provides a selector for monitoring their readiness.

%prep
%autosetup -n %{name}-%{name}-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-2.0.txt

%changelog
%autochangelog
