# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           commons-parent
Version:        65
Release:        %autorelease
Summary:        Parent POMs for Apache Commons components
License:        Apache-2.0
URL:            https://commons.apache.org/commons-parent-pom.html
VCS:            git:https://github.com/apache/commons-parent.git
#!RemoteAsset:  sha256:a64719dd2018b6f5f24776605b086d714a077c9059a95e1fdcc2d07c47db7398
Source0:        https://codeload.github.com/apache/commons-parent/tar.gz/refs/tags/rel/commons-parent-%{version}#/commons-parent-%{version}.tar.gz
#!RemoteAsset:  sha256:96e718baf534874ee62ce4d42de265f2ddacd88391a540e030d59d98fa7c4408
Source17:       https://maven.aliyun.com/repository/central/org/apache/commons/commons-parent/17/commons-parent-17.pom
#!RemoteAsset:  sha256:87cd27e1a02a5c3eb6d85059ce98696bb1b44c2b8b650f0567c86df60fa61da7
Source39:       https://maven.aliyun.com/repository/central/org/apache/commons/commons-parent/39/commons-parent-39.pom
#!RemoteAsset:  sha256:1e1f7de9370a7b7901f128f1dacd1422be74e3f47f9558b0f79e04c0637ca0b4
Source48:       https://maven.aliyun.com/repository/central/org/apache/commons/commons-parent/48/commons-parent-48.pom
BuildArch:      noarch
BuildSystem:    maven

# Plugins configured by these parents are build dependencies of the children.
# Only the inherited parents and imported BOM are needed to load the models.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:7)
BuildRequires:  mvn(org.apache:apache:pom:16)
BuildRequires:  mvn(org.apache:apache:pom:21)
BuildRequires:  mvn(org.apache:apache:pom:31)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.10.1)
Requires:       java-headless
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:7)
Requires:       mvn(org.apache:apache:pom:16)
Requires:       mvn(org.apache:apache:pom:21)
Requires:       mvn(org.apache:apache:pom:31)
Requires:       mvn(org.junit:junit-bom:pom:5.10.1)

Obsoletes:      commons-parent-39 < 40
Obsoletes:      commons-parent-65 < 66

%description
Apache Commons libraries inherit build settings from these parent POMs.
Each release uses its own dependency management and plugin configuration.

%prep
%autosetup -n commons-parent-rel-commons-parent-%{version}
cp -p %{SOURCE17} commons-parent-17.pom
cp -p %{SOURCE39} commons-parent-39.pom
cp -p %{SOURCE48} commons-parent-48.pom
cp -p pom.xml commons-parent-%{version}.pom

%build
for v in 17 39 48; do
    %mvn_compat_version "org.apache.commons:commons-parent:pom:$v" "$v"
    %mvn_artifact -Dtype=pom "commons-parent-$v.pom"
done
%mvn_compat_version org.apache.commons:commons-parent:pom:%{version} "" %{version}
%mvn_artifact -Dtype=pom commons-parent-%{version}.pom

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
