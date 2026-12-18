# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Release5.10 in the upstream SourceForge repository.
%global commit e07072b007845c76e1122411a16b35be42ded39b

Name:           opencsv
Version:        5.10
Release:        %autorelease
Summary:        CSV parser and writer for Java
License:        Apache-2.0
URL:            https://opencsv.sourceforge.net/
VCS:            git:https://git.code.sf.net/p/opencsv/source
#!RemoteAsset:  sha256:d072968c238a9eb57837d8409a289006c850a6d2ea9abd80ebe9fd80b2bdf9c9
Source0:        https://sourceforge.net/code-snapshots/git/o/op/opencsv/source.git/opencsv-source-%{commit}.zip?download=1#/opencsv-%{version}.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  unzip

%description
OpenCSV reads and writes delimited records, including quoted fields,
embedded line breaks and mappings between columns and Java beans.

%prep
%autosetup -n opencsv-source-%{commit}
# BeanUtils now supplies an explicit Java module descriptor.
sed -i 's/requires commons.beanutils;.*/requires org.apache.commons.beanutils;/' src/main/java9/module-info.java
%pom_xpath_remove "pom:profile[pom:id!='jpms']"
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :gmavenplus-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE_Modifications

%changelog
%autochangelog
