# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# opencsv5.12.0 in the upstream SourceForge repository.
%global commit 66171503e62056833297e9192830f8a9b83659c7

Name:           opencsv
Version:        5.12.0
Release:        %autorelease
Summary:        CSV parser and writer for Java
License:        Apache-2.0
URL:            https://opencsv.sourceforge.net/
VCS:            git:https://git.code.sf.net/p/opencsv/source
#!RemoteAsset:  sha256:4be1864f9a9e8f236d7b56e51d012cef5d242c8e6b9bcfb80095a3883f40b3b6
Source0:        https://sourceforge.net/code-snapshots/git/o/op/opencsv/source.git/opencsv-source-%{commit}.zip?version=%{version}#/opencsv-%{version}.zip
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
BuildRequires:  mvn(org.junit:junit-bom:pom:5.13.4)
BuildRequires:  unzip

%description
OpenCSV reads and writes delimited records, including quoted fields,
embedded line breaks and mappings between columns and Java beans.

%prep
%autosetup -n opencsv-source-%{commit}
# BeanUtils now supplies an explicit Java module descriptor.
sed -i 's/requires commons.beanutils;.*/requires org.apache.commons.beanutils;/' src/main/java9/module-info.java
# Select the packaged maintenance release of the imported JUnit BOM.
%pom_xpath_set pom:properties/pom:dep.junit.version 5.13.4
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
