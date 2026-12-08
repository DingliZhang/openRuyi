# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-classworlds
Version:        2.8.0
Release:        %autorelease
Summary:        Class loader management for Plexus
License:        Apache-2.0 AND Plexus
URL:            https://github.com/codehaus-plexus/plexus-classworlds
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:398b13571528cb380b833513352d276ed69f642cf9c302dc9fe3239436209819
Source0:        %{fedora_source}/plexus-classworlds.tar.zst/sha512/04060cb286681ae2d7b2e3f0d0e54278ca4f294d0c14903ce97ebd0932217629baa820ad7f6bd0f68ca17aade633c27b00f85dd1f964a6d39e533663e971810c/plexus-classworlds.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
%endif

%description
Class loader management for Plexus.

%prep
%autosetup -n downstream/plexus-classworlds -p1

%mvn_alias : classworlds:classworlds
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_xpath_inject pom:properties '<argLine/>'

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE-Codehaus.txt LICENSE.txt

%changelog
%autochangelog
