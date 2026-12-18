# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           aopalliance
Version:        1.0
Release:        %autorelease
Summary:        Interfaces for aspect-oriented Java frameworks
License:        LicenseRef-openRuyi-Public-Domain
URL:            https://aopalliance.sourceforge.net/
# VCS: No VCS link available
#!RemoteAsset:  sha256:b7745e7b47ee1bab448cc6ab83f4808a1936c93c2904b679f83bb34f257793ba
Source0:        %{fedora_source}/aopalliance.tar.zst/sha512/f165a90fe028cb7adaffef12472d41ac4d32382f34adb8180d24e1d279b7133fb6e593754765f6f8671f849c90899b7add5d4d5b7363c3bf82669a998cac7a60/aopalliance.tar.zst
#!RemoteAsset:  sha256:26e82330157d6b844b67a8064945e206581e772977183e3e31fec6058aa9a59b
Source1:        https://maven.aliyun.com/repository/central/aopalliance/aopalliance/%{version}/aopalliance-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  xmvn
%endif

%description
Interfaces for aspect-oriented Java frameworks.

%prep
%autosetup -n downstream/aopalliance
# The public domain declaration is in the published POM.
cp -p %{SOURCE1} aopalliance.pom

%build
mkdir -p src/org classes
cp -a aopalliance src/org/
find src -name '*.java' > sources
javac --release 8 -d classes @sources
jar --create --file aopalliance.jar -C classes .
%{?jpb_env} %mvn_artifact %{SOURCE1} aopalliance.jar

%install
%mvn_install

%files -f .mfiles
%license aopalliance.pom

%changelog
%autochangelog
