# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           plexus-languages
Version:        1.8.0
Release:        %autorelease
Summary:        Java language model for Plexus
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-languages
#!RemoteAsset:  sha256:95f1f3220aa57744d680505b7e8ce385ee23233a9c99e6d02f8e7fd00e9d59fb
Source0:        https://github.com/codehaus-plexus/plexus-languages/archive/refs/tags/plexus-languages-%{version}.tar.gz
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
%autosetup -n plexus-languages-plexus-languages-%{version}

cp -p %{SOURCE1} .
%pom_remove_plugin :maven-enforcer-plugin

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
