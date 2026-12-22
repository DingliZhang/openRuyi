# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global avro_version          1.11.5
%global failureaccess_version 1.0.3
%global guava_version         33.8.0
%global protobuf_version      3.25.9

Name:           hadoop-thirdparty
Version:        1.6.0
Release:        %autorelease
Summary:        Relocated Java libraries for Apache Hadoop
License:        Apache-2.0 AND BSD-3-Clause AND CC0-1.0 AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop-thirdparty.git
#!RemoteAsset:  sha256:dbb20254677001810413ca72a387798ecc16a705db535feb8f2aa35b7c616b98
Source0:        https://downloads.apache.org/hadoop/thirdparty/thirdparty-%{version}/hadoop-thirdparty-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:failureaccess) = %{failureaccess_version}
BuildRequires:  mvn(com.google.guava:guava) = %{guava_version}.jre
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:%{protobuf_version})
BuildRequires:  mvn(org.apache.avro:avro:%{avro_version})
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache:apache:pom:21)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

Provides:       bundled(avro) = %{avro_version}
Provides:       bundled(failureaccess) = %{failureaccess_version}
Provides:       bundled(guava) = %{guava_version}
Provides:       bundled(protobuf-java) = %{protobuf_version}

%description
Apache Hadoop uses these relocated versions of Avro, Guava, and Protocol
Buffers to isolate their classes from applications that use the same libraries.

%prep
%autosetup -n hadoop-thirdparty-%{version}-src

# Use the same Avro 1.11 patch release as Hadoop 3.5.0.
%pom_xpath_set pom:properties/pom:avro.version %{avro_version}
%pom_xpath_set pom:properties/pom:guava.version %{guava_version}-jre
%pom_xpath_set pom:properties/pom:protobuf_3.version %{protobuf_version}

# Both the HDFS router and the cloud connectors use the upstream relocated
# Checker qualifiers. The other Guava annotations remain system libraries.
%pom_xpath_inject '//pom:artifactSet' '
    <includes>
      <include>com.google.guava:guava</include>
      <include>com.google.guava:failureaccess</include>
      <include>org.checkerframework:checker-qual</include>
    </includes>' hadoop-shaded-guava
%pom_xpath_inject '//pom:relocation[pom:pattern="com/google/"]' '
    <excludes>
      <exclude>com.google.errorprone.**</exclude>
      <exclude>com.google.j2objc.**</exclude>
    </excludes>' hadoop-shaded-guava
%pom_xpath_inject '//pom:filters' '
    <filter>
      <artifact>com.google.guava:guava</artifact>
      <excludes><exclude>META-INF/versions/9/module-info.class</exclude></excludes>
    </filter>' hadoop-shaded-guava
%pom_add_dep com.google.errorprone:error_prone_annotations hadoop-shaded-guava
%pom_add_dep com.google.j2objc:j2objc-annotations hadoop-shaded-guava
%pom_add_dep org.jspecify:jspecify hadoop-shaded-guava

# Avro excludes all transitive dependencies. Its public API exposes Jackson,
# and the codecs and logging API remain external.
%pom_add_dep com.fasterxml.jackson.core:jackson-annotations hadoop-shaded-avro_1_11
%pom_add_dep com.fasterxml.jackson.core:jackson-core hadoop-shaded-avro_1_11
%pom_add_dep com.fasterxml.jackson.core:jackson-databind hadoop-shaded-avro_1_11
%pom_add_dep com.github.luben:zstd-jni::runtime hadoop-shaded-avro_1_11
%pom_add_dep org.apache.commons:commons-compress::runtime hadoop-shaded-avro_1_11
%pom_add_dep org.slf4j:slf4j-api::runtime hadoop-shaded-avro_1_11
%pom_add_dep org.tukaani:xz::runtime hadoop-shaded-avro_1_11
%pom_add_dep org.xerial.snappy:snappy-java::runtime hadoop-shaded-avro_1_11

# Keep the binary distribution inventory in sync with the bundled classes.
checker_version=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.checkerframework:checker-qual)')
sed -i -e 's/org.apache.avro:avro:1.11.4/org.apache.avro:avro:%{avro_version}/' \
    -e '/^org.jspecify:/d; /^com.google.errorprone:/d; /^com.google.j2objc:/d' \
    -e "s/org.checkerframework:checker-qual:jar:3.8.0/org.checkerframework:checker-qual:jar:$checker_version/" LICENSE-binary

# These modules produce shaded JARs. The other plugins here serve upstream
# release validation, reporting, or OSGi packaging for other project types.
%pom_remove_plugin :dependency-check-maven
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin org.apache.rat:apache-rat-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/

%changelog
%autochangelog
