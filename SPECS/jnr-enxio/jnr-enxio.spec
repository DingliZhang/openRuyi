# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-enxio
Version:        0.33.6
Release:        %autorelease
Summary:        Native channels and selectors for Java NIO
License:        Apache-2.0
URL:            https://github.com/jnr/jnr-enxio
VCS:            git:https://github.com/jnr/jnr-enxio.git
#!RemoteAsset:  sha256:decc220eb4d035c1b36e295b43d9bdfa690f5ac219393c5eb363f00bd0cc3f19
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
BuildRequires:  mvn(com.github.jnr:jnr-parent:pom:)

%description
JNR Enxio wraps native file descriptors as Java NIO channels and
provides a selector for monitoring their readiness.

%prep
%autosetup -n %{name}-%{name}-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt
%pom_remove_plugin :central-publishing-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-2.0.txt

%changelog
%autochangelog
