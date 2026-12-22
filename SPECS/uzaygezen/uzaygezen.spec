# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           uzaygezen
Version:        0.2
Release:        %autorelease
Summary:        Multidimensional indexing based on space-filling curves
License:        Apache-2.0
URL:            https://code.google.com/archive/p/uzaygezen/
# VCS: No VCS link available
#!RemoteAsset:  sha256:69cc5203fc5c39a54255668309f46445fcafdcd6d83869472644c49166b60656
Source0:        https://google-code-archive-source.storage.googleapis.com/v2/code.google.com/%{name}/source-archive.zip#/%{name}-archive.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Uzaygezen provides Hilbert curve indexing and range queries for
multidimensional data in Java.

%prep
# The release has separate Subversion tags for the parent and core module.
%setup -q -c -T
unzip -q %{SOURCE0} '%{name}/tags/%{name}-%{version}/pom.xml' \
    '%{name}/tags/%{name}-%{version}/COPYING' \
    '%{name}/tags/%{name}-core-%{version}/*' -x '*/.svn/*'
mv %{name}/tags/%{name}-%{version}/{COPYING,pom.xml} .
mv %{name}/tags/%{name}-core-%{version} core
%pom_remove_plugin :maven-compiler-plugin
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j core
%pom_xpath_remove "pom:dependency[pom:scope='test']" core

%files -f .mfiles
%license COPYING

%changelog
%autochangelog
