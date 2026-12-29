# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           jsr305
Version:        3.0.2
Release:        %autorelease
Summary:        Static analysis annotations for Java
License:        BSD-3-Clause
URL:            https://jcp.org/en/jsr/detail?id=305
# VCS: No VCS link available
#!RemoteAsset:  sha256:d884a950e62727b9fcb9a5b3962bad59f2cc8172508a5d990661cd03fe632e0b
Source0:        %{fedora_source}/jsr-305.tar.zst/sha512/a554c552f3c9b333bf207155f14957f0344dc905c575853a2aff867517efc067f3bd0d79acb2727c46a788fea63f3d2b2bf344ef583b00232f294fcd8f86b55f/jsr-305.tar.zst
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  xmvn
%endif

%description
Static analysis annotations for Java.

%prep
%autosetup -n downstream/jsr-305
%pom_remove_parent ri

%build
mkdir classes
find ri/src/main/java -name '*.java' > sources
javac --release 8 -d classes @sources
jar --create --file jsr305.jar -C classes .
%{?jpb_env} %mvn_artifact ri/pom.xml jsr305.jar

%install
%mvn_install

%files -f .mfiles
%license ri/LICENSE

%changelog
%autochangelog
