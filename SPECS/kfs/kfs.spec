# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           kfs
Version:        0.3
Release:        %autorelease
Summary:        Java bindings for the Kosmos file system
License:        Apache-2.0
URL:            https://sourceforge.net/projects/kosmosfs/
#!RemoteAsset:  sha256:16b269a1f4455c0ac4c2ef4ce8639f7d2f078dfae64391ce44e9b6b01d0298ea
Source0:        https://downloads.sourceforge.net/project/kosmosfs/kosmosfs/kfs-%{version}/kfs-%{version}.tar.gz
#!RemoteAsset:  sha256:be1d62fb179b7ec4852751ea06677d66052df5fc01c2eafc79452e75a5c165f8
Source1:        https://maven.aliyun.com/repository/central/net/sf/kosmosfs/kfs/%{version}/kfs-%{version}.pom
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
%mvn_artifact %{SOURCE1} build/kfs-%{version}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.txt
%license LICENSE.txt

%changelog
%autochangelog
