# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           parquet-format
Version:        2.14.0
Release:        %autorelease
Summary:        Apache Parquet file format metadata for Java
License:        Apache-2.0
URL:            https://github.com/apache/parquet-format
VCS:            git:https://github.com/apache/parquet-format.git
#!RemoteAsset:  sha256:e5b28a999b58fde4f790b2c6c5a017e728c20cecdab11591acb925ef8e6573be
Source0:        https://codeload.github.com/apache/parquet-format/tar.gz/refs/tags/apache-parquet-format-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  thrift-java-compiler
BuildRequires:  mvn(org.apache:apache:pom:39)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.apache.thrift:libthrift)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Apache Parquet format specification defines the metadata stored
in columnar files. This package provides Java bindings generated from
the canonical Thrift schema independently of Hadoop.

%prep
%autosetup -n parquet-format-apache-parquet-format-%{version}
# Use the compiler built with the same Thrift Java runtime.
%pom_xpath_set pom:properties/pom:thrift.executable %{_libexecdir}/thrift-java/thrift
thrift_version="$(rpm -q --qf '%%{VERSION}' thrift-java-compiler)"
%pom_xpath_set pom:properties/pom:thrift.version "$thrift_version"
mkdir -p src/main/java
%{_libexecdir}/thrift-java/thrift --gen java:generated_annotations=suppress -out src/main/java src/main/thrift/parquet.thrift
%pom_remove_plugin :thrift-maven-plugin
%pom_remove_plugin :maven-shade-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :apache-rat-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
