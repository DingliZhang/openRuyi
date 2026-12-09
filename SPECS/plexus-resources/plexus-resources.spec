# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Reuse the Maven bootstrap dependencies while the toolchain is brought up.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-resources
Version:        1.3.0
Release:        %autorelease
Summary:        Resource management utilities for Plexus
License:        Apache-2.0
URL:            https://codehaus-plexus.github.io/plexus-resources/
VCS:            git:https://github.com/codehaus-plexus/plexus-resources.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:8204a8f1b2a8e1fb0316c972b115e9e8ac963281031db613788023031acf59dd
Source0:        %{fedora_source}/plexus-resources.tar.zst/sha512/ea1d9d16733c549f30fdced3a06ff514ee0d39b890b68339b7f28f104b52dedadf8cd9c441f5e12c5f4aaa61b58af3fed1393434133d6e7cb0f4bb59025769c6/plexus-resources.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.0.2)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
%endif

Requires:       mvn(org.codehaus.plexus:plexus-utils:4.0.2)

%description
Plexus Resources resolves resource files from the class path, filesystem,
and configured resource locators.

%prep
%autosetup -n downstream/%{name}

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar > jar-contents
grep -Fx 'org/codehaus/plexus/resource/ResourceManager.class' jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
