# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

%global parent_url https://archive.apache.org/dist/maven/pom

Name:           apache-parent
Version:        40
Release:        %autorelease
Summary:        Apache Software Foundation parent POMs
License:        Apache-2.0
URL:            https://maven.apache.org/pom/asf/
VCS:            git:https://github.com/apache/maven-apache-parent.git
#!RemoteAsset:  sha256:182ad0954e4a60bc73cafcaab595d39d65b8156f7085f0b87505907eb03fe608
Source0:        %{parent_url}/apache-%{version}-source-release.zip
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:1397ce1db433adc9f223dbf07496d133681448751f4ae29e58f68e78fb4b6c25
Source7:        https://maven.aliyun.com/repository/central/org/apache/apache/7/apache-7.pom
#!RemoteAsset:  sha256:3fc17396cbdb61dd048d9c012700dcbb2683fc57f8b580318fdb375140d3adcf
Source14:       %{parent_url}/apache-14-source-release.zip
#!RemoteAsset:  sha256:9f85ff2fd7d6cb3097aa47fb419ee7f0ebe869109f98aba9f4eca3f49e74a40e
Source16:       https://maven.aliyun.com/repository/central/org/apache/apache/16/apache-16.pom
#!RemoteAsset:  sha256:caaa0cbfa374157cac65548aebed0125c9b81c2bf9112937889120e41cc9fe2c
Source18:       %{parent_url}/apache-18-source-release.zip
#!RemoteAsset:  sha256:cc350f9cb665fd0c6e82296c5a624d9d21a418bedefc2a119ec94a477f6edbac
Source21:       %{parent_url}/apache-21-source-release.zip
#!RemoteAsset:  sha256:b751d2449f827690a1b86e467bfd57127fadf91eb3d4bbb7945d3a1bdab6636e
Source23:       %{parent_url}/apache-23-source-release.zip
#!RemoteAsset:  sha256:0ca89840c8c015d481621878e064bfa6246b6bfe977d4866aa46fcba4db594c9
Source27:       %{parent_url}/apache-27-source-release.zip
#!RemoteAsset:  sha256:aa38e03caccc37b5705a08a8ac521f6106bc7d775cf1b84a5cd8c7706573f53e
Source29:       %{parent_url}/apache-29-source-release.zip
#!RemoteAsset:  sha256:2af66599eefe684feb10552d1567ff23d6e8b11536bf596985b06ae047cd2da2
Source30:       %{parent_url}/apache-30-source-release.zip
#!RemoteAsset:  sha256:7e6c4d0bbc384f6e3ad479aa95676d865c7f97778e362e386ad9aa03239644a8
Source31:       %{parent_url}/apache-31-source-release.zip
#!RemoteAsset:  sha256:ebd354ed166c9d53cf7627847f817576f7ea5f5cf90da0424f4eb3f748cbf537
Source33:       https://codeload.github.com/apache/maven-apache-parent/tar.gz/refs/tags/apache-33#/apache-33.tar.gz
#!RemoteAsset:  sha256:920a838dd76dfb533d2ae5f900162d36aef49f4f21f279905ae15963c0c5bf8d
Source34:       %{parent_url}/apache-34-source-release.zip
#!RemoteAsset:  sha256:60b2fc5dea92375de13b8cbe08d5fa0553a6585bcd136bb4b1efa5872ca4ea88
Source35:       %{parent_url}/apache-35-source-release.zip
#!RemoteAsset:  sha256:b764d1ee2ad137f729c95a01e8e3202a25eeb3ea650eda42143864454efd43a2
Source37:       %{parent_url}/apache-37-source-release.zip
# Preserve the offline build configuration used by Velocity Master 7.
Patch2000:      2000-keep-offline-build-independent-of-staging-plugins.patch
BuildArch:      noarch

# The published parent 16 configures remote resources for its children.
# Leave their build plugins to the inheriting packages. These root POMs
# have no external parent or imported BOM.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif
BuildRequires:  unzip
Requires:       java-headless
Requires:       javapackages-filesystem

Obsoletes:      apache-parent-14 < 15
Obsoletes:      apache-parent-16 < 17
Obsoletes:      apache-parent-21 < 22
Obsoletes:      apache-parent-23 < 24
Obsoletes:      apache-parent-27 < 28
Obsoletes:      apache-parent-29 < 30
Obsoletes:      apache-parent-30 < 31
Obsoletes:      apache-parent-31 < 32
Obsoletes:      apache-parent-33 < 34
Obsoletes:      apache-parent-35 < 36
Obsoletes:      apache-parent-37 < 38

%description
Apache projects inherit Maven build settings from these parent POMs.
Each project selects the parent version specified in its own POM.

%prep
%setup -q -c -a 14 -a 18 -a 21 -a 23 -a 27 -a 29 -a 30 -a 31 -a 33 -a 34 -a 35 -a 37
install -Dpm 0644 %{SOURCE7} apache-7/pom.xml
install -Dpm 0644 %{SOURCE16} apache-16/pom.xml
cp -p %{SOURCE1} LICENSE-2.0.txt
mv maven-apache-parent-apache-33 apache-33
pushd apache-33
%patch -P 2000 -p1
popd

# Retain pluginManagement. Offline builds install their own license resources.
for v in 14 18 21 23 27 29 30 31 34 35 37 %{version}; do
    for plugin in maven-remote-resources-plugin maven-enforcer-plugin maven-site-plugin; do
        %pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']" "apache-$v"
    done
    install -Dpm 0644 "apache-$v/NOTICE" "notices/NOTICE-$v"
done

%build
for dir in apache-*; do
    v=${dir#apache-}
    %mvn_compat_version "org.apache:apache:pom:$v" "$v"
    %mvn_artifact -Dtype=pom "$dir/pom.xml"
done

%install
%mvn_install

%files -f .mfiles
%doc apache-%{version}/README.md
%license LICENSE-2.0.txt notices

%changelog
%autochangelog
