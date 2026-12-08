# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-languages
Version:        1.2.0
Release:        %autorelease
Summary:        Java language model for Plexus
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-languages
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:98e9e259eb7a489437463a86aa17c6b96d6041d90acbf2e0bfa0b9ba887b7767
Source0:        %{fedora_source}/plexus-languages.tar.zst/sha512/86e2979e552b00339595343a72d3c0edf40534de72646c6d1dd9e2244788c437bfaa2562d69d69efcabd056d72aef723ced30c6d8712c208260e232ad70ce3d8/plexus-languages.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
%endif

%description
Java language model for Plexus.

%prep
%autosetup -n downstream/plexus-languages -p1

cp -p %{SOURCE1} .
%pom_remove_plugin :maven-enforcer-plugin

# The integration test requires the Mockito Jupiter extension.
%pom_remove_dep org.mockito:mockito-junit-jupiter plexus-java
rm plexus-java/src/test/java/org/codehaus/plexus/languages/java/jpms/LocationManagerIT.java

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
