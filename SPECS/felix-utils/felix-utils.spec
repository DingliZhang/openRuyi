# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           felix-utils
Version:        1.11.10
Release:        %autorelease
Summary:        Utility classes for Apache Felix and OSGi
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:25683c3121b8669578db139f35bc19febb54c9eda8456186726873f6600e7fb8
Source0:        https://codeload.github.com/apache/felix-dev/tar.gz/refs/tags/org.apache.felix.utils-%{version}#/org.apache.felix.utils-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven


BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  utils/pom.xml
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.cm)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.service)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)

%description
Apache Felix Utils supplies OSGi version handling, manifest and filter
parsing, configuration utilities, and service tracking helpers.

%prep
%autosetup -n felix-dev-org.apache.felix.utils-%{version}
# Bnd implements the Repository 1.1 expression and builder APIs on top of
# the findProviders method implemented by Felix for Repository 1.0.
%pom_add_dep biz.aQute.bnd:biz.aQute.bndlib utils
sed -i 's/implements Repository {/extends aQute.bnd.osgi.repository.BaseRepository {/' \
    utils/src/main/java/org/apache/felix/utils/repository/{Base,Aggregate}Repository.java
%pom_remove_plugin :apache-rat-plugin utils
%pom_change_dep org.osgi:osgi.core org.osgi:org.osgi.core:any:provided utils
# The distribution ships the Compendium APIs in individual modules.
%pom_change_dep org.osgi:osgi.cmpn org.osgi:org.osgi.service.cm:any:provided utils
%pom_add_dep org.osgi:org.osgi.namespace.service:any:provided utils
%pom_add_dep org.osgi:org.osgi.service.repository:any:provided utils
%pom_add_dep org.osgi:org.osgi.util.promise:any:provided utils
%pom_add_dep org.osgi:org.osgi.util.tracker:any:provided utils
%pom_add_dep org.osgi:org.osgi.service.log:any:provided utils

%files -f .mfiles
%license utils/LICENSE utils/NOTICE

%changelog
%autochangelog
