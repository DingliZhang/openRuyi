# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Use the bootstrap Ant and XMvn until the standalone build tools are available.
%bcond bootstrap 1

Name:           xz-java
Version:        1.12
Release:        %autorelease
Summary:        XZ compression library for Java
License:        0BSD
URL:            https://tukaani.org/xz/java.html
VCS:            git:https://github.com/tukaani-project/xz-java.git
#!RemoteAsset:  sha256:d563ba12babaf977f02207c7e474ad41f8ca701efd35ff82abe26c54d66ab68d
Source0:        https://tukaani.org/xz/xz-java-%{version}.zip
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  ant
BuildRequires:  xmvn
%endif

%description
XZ compression library for Java.

%prep
%autosetup -c -n xz-java-%{version}

%build
%{?jpb_env} ant jar pom
%{?jpb_env} %mvn_artifact build/pom/xz.pom build/jar/xz.jar

%install
%mvn_install

%files -f .mfiles
%license COPYING LICENSES/0BSD.txt

%changelog
%autochangelog
