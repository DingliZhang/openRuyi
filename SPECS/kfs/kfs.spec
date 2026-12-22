# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           kfs
Version:        0.5
Release:        %autorelease
Summary:        Java bindings for the Kosmos file system
License:        Apache-2.0
URL:            https://sourceforge.net/projects/kosmosfs/
# VCS: No VCS link available
#!RemoteAsset:  sha256:c753786c60b4974de1fb4fd31a6122a4851ed1b237ca6f05bdcd96bac65f24ed
Source0:        https://downloads.sourceforge.net/project/kosmosfs/kosmosfs/kfs-%{version}/kfs-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  maven-local

%description
KFS provides Java bindings for the Kosmos distributed file system. The
Hadoop MiniCluster client includes these interfaces for compatibility.
Connecting to a KFS server requires its native kfs_access library.

%prep
%autosetup

%build
mkdir -p build/lib
%ant jar
# The 0.5 source release has no published Maven POM.
%mvn_artifact net.sf.kosmosfs:kfs:%{version} build/kfs-%{version}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.txt
%license LICENSE.txt

%changelog
%autochangelog
