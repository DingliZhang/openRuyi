# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1

Name:           beust-jcommander
Version:        1.82
Release:        %autorelease
Summary:        Command-line argument parser for Java
License:        Apache-2.0
URL:            https://jcommander.org/
VCS:            git:https://github.com/cbeust/jcommander.git
#!RemoteAsset:  sha256:1c3c4c3d29821bedf3d7a2a5fa3285a45dbfe24956f3f7d8762043716a0c894a
Source0:        https://github.com/cbeust/jcommander/archive/refs/tags/%{version}.tar.gz
#!RemoteAsset:  sha256:246344170b513b801ccf812234d4e1324a0f6ed2a81e90aa618913b66b9cc173
Source1:        https://maven.aliyun.com/repository/central/com/beust/jcommander/%{version}/jcommander-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  xmvn
%endif

%description
Command-line argument parser for Java.

%prep
%autosetup -n jcommander-%{version}
chmod 0644 license.txt

%build
mkdir classes
find src/main/java -name '*.java' > sources
javac --release 8 -d classes @sources
jar --create --file jcommander.jar -C classes .
%{?jpb_env} %mvn_artifact %{SOURCE1} jcommander.jar

%install
%mvn_install

%files -f .mfiles
%license license.txt

%changelog
%autochangelog
