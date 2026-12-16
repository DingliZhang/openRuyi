# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-orc-format
Version:        1.1.1
Release:        %autorelease
Summary:        File format definitions for Apache ORC
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://orc.apache.org/
VCS:            git:https://github.com/apache/orc-format.git
#!RemoteAsset:  sha256:838b80a1632e82a75022fded1e9a254919b95430c833897cd0408325dfcd3538
Source0:        https://codeload.github.com/apache/orc-format/tar.gz/refs/tags/v%{version}#/orc-format-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache:apache:pom:29)
BuildRequires:  protobuf-25-compiler

%description
Apache ORC defines a columnar storage format for Hadoop workloads. This
package contains the Java bindings for its on-disk protocol and the
relocated Protobuf variant used by Spark.

%prep
%autosetup -n orc-format-%{version}
%pom_xpath_remove pom:repositories
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :protoc-jar-maven-plugin
%pom_remove_plugin :build-helper-maven-plugin
# This module has no Hive classes. Both shade goals relocate the same Protobuf code.
%pom_xpath_remove "pom:execution[pom:id='nohive']"
%pom_xpath_inject "pom:execution[pom:id='shaded-protobuf']/pom:configuration" '<createDependencyReducedPom>false</createDependencyReducedPom>'
%pom_change_dep com.google.protobuf:protobuf-java ::3.25.5
%mvn_package :orc-format:jar:shaded-protobuf: __default

# Use the system compiler matching the 3.x runtime used by Hive.
mkdir -p src/main/java
%{_libexecdir}/protobuf-25/protoc -I src/main/proto --java_out=src/main/java src/main/proto/orc/proto/orc_proto.proto
cp %{_licensedir}/protobuf-25-java/LICENSE LICENSE-protobuf

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE LICENSE-protobuf

%changelog
%autochangelog
