# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-arrow-java
Version:        20.0.0
Release:        %autorelease
Summary:        In-memory columnar data libraries for Java
License:        Apache-2.0
URL:            https://arrow.apache.org/java/
VCS:            git:https://github.com/apache/arrow-java.git
#!RemoteAsset:  sha256:994d1f8074ec737e38c01ecb8d743b36a2a2cea5f8c202c6a342e76e0215f4ee
Source0:        https://codeload.github.com/apache/arrow-java/tar.gz/refs/tags/v%{version}#/arrow-java-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  flatbuffers
BuildRequires:  fmpp
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.flatbuffers:flatbuffers-java)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache:apache:pom:40)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.immutables:value-annotations)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
Apache Arrow provides a columnar memory format and a common representation
for exchanging data. The Java libraries include vectors, memory allocators,
Netty integration, stream and file readers, and LZ4 and Zstandard codecs.

%prep
%autosetup -n arrow-java-%{version}
rm .mvn/extensions.xml
# Keep the Java format, memory and vector modules and the IPC codecs.
%pom_xpath_remove "pom:modules/pom:module[not(.='bom' or .='format' or .='memory' or .='vector' or .='compression')]"
%pom_xpath_remove pom:profiles
# The native classifier extension is only used by Flight protobuf generation.
%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" . memory/memory-netty vector compression
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import' and not(pom:artifactId='arrow-bom' or pom:artifactId='netty-bom' or pom:artifactId='jackson-bom')]"
%pom_xpath_set "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='slf4j-api']/pom:version" 2

# Keep the Immutables annotation processor and skip static analysis and reports.
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :git-commit-id-maven-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :maven-project-info-reports-plugin . bom
%pom_remove_plugin :maven-site-plugin . bom
%pom_remove_plugin :spotless-maven-plugin . bom format
%pom_remove_plugin :maven-checkstyle-plugin . format
%pom_remove_plugin :maven-compiler-plugin format memory/memory-core vector
%pom_remove_plugin :maven-shade-plugin vector

# Match the generated Java bindings to the installed FlatBuffers runtime.
rm -r format/src/main/java/org/apache/arrow/flatbuf
flatc --java -o format/src/main/java arrow-format/*.fbs

# Invoke FMPP directly with the same templates and type tables as the Maven goal.
%pom_remove_plugin :drill-fmpp-maven-plugin vector
pushd vector
fmpp -C src/main/codegen/config.fmpp -S src/main/codegen/templates -O src/main/java
popd

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
