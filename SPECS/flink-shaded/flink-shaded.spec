# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The relocated Netty JARs contain the system JNI libraries.
%global debug_package %{nil}
%global guava_version 33.4.8-jre

Name:           flink-shaded
Version:        22.0
Release:        %autorelease
Summary:        Relocated Java dependencies for Apache Flink
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0 AND MIT
URL:            https://flink.apache.org/
VCS:            git:https://github.com/apache/flink-shaded.git
#!RemoteAsset:  sha256:b6c7a64b794728a681f2a4592db29d6a62834cb4c0c6c5eff2f0aea2b198f561
Source0:        https://codeload.github.com/apache/%{name}/tar.gz/refs/tags/release-%{version}#/%{name}-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-csv)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jsonSchema)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava:%{guava_version})
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-tcnative::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-tcnative-classes)
BuildRequires:  mvn(io.swagger.core.v3:swagger-core)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(net.minidev:json-smart)
BuildRequires:  mvn(org.apache:apache:pom:18)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper:3.5)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper:3.6)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper:3.7)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-yaml)
Requires:       apr%{?_isa}
Requires:       libstdc++%{?_isa}
Requires:       openssl%{?_isa}

%description
Apache Flink uses these libraries in its own Java namespaces to avoid
conflicts between the dependencies of Flink and user applications.

%prep
%autosetup -n %{name}-release-%{version}
%pom_xpath_inject pom:properties '<maven.compiler.target>11</maven.compiler.target>'
%pom_remove_plugin :exec-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-enforcer-plugin

# The published artifact versions include the underlying library version.
library_version() {
    rpm -q --qf '%%{VERSION}' --whatprovides "mvn($1)"
}
jackson_version=$(library_version com.fasterxml.jackson.core:jackson-core)
%pom_xpath_set pom:properties/pom:jackson.version "$jackson_version"
%pom_xpath_set /pom:project/pom:version "$jackson_version-%{version}" flink-shaded-jackson-parent
%pom_xpath_set /pom:project/pom:parent/pom:version "$jackson_version-%{version}" flink-shaded-jackson-parent/flink-shaded-*
%pom_xpath_set pom:properties/pom:asm.version "$(library_version org.ow2.asm:asm)" flink-shaded-asm-9
%pom_xpath_set pom:properties/pom:netty.version "$(library_version io.netty:netty-all)"
# All four upstream reactors publish the same artifact ID. Keep their
# versions distinct and make the distribution ZooKeeper the default.
zk=(flink-shaded-zookeeper-parent/flink-shaded-zookeeper-3{5,6,7,8})
for series in 3.5 3.6 3.7; do
    zkv=$(library_version "org.apache.zookeeper:zookeeper:$series")
    %pom_xpath_set pom:properties/pom:zookeeper.version "$zkv" "flink-shaded-zookeeper-parent/flink-shaded-zookeeper-${series/./}"
    %mvn_compat_version "org.apache.flink:flink-shaded-zookeeper-3::$zkv-%{version}" "$zkv-%{version}"
done
%pom_xpath_set pom:properties/pom:zookeeper.version "$(library_version org.apache.zookeeper:zookeeper)" "${zk[3]}"
%pom_xpath_set pom:properties/pom:guava.version %{guava_version}

# Keep Guava's failureaccess and annotations in both relocated namespaces.
%pom_xpath_remove "pom:exclusion[pom:artifactId='failureaccess' or pom:artifactId='error_prone_annotations' or pom:artifactId='j2objc-annotations']" "${zk[@]}"
%pom_xpath_inject pom:artifactSet/pom:includes '
  <include>com.google.errorprone:error_prone_annotations</include>
  <include>com.google.j2objc:j2objc-annotations</include>' flink-shaded-guava-33

# These artifacts are embedded by the shade plugin. Do not add runtime
# dependencies on the unrelocated copies to the XMvn package metadata.
%pom_xpath_inject /pom:project/pom:dependencies/pom:dependency '<optional>true</optional>' \
    flink-shaded-asm-9 flink-shaded-guava-33 flink-shaded-jackson-parent/flink-shaded-* \
    flink-shaded-netty-4 flink-shaded-netty-tcnative-{dynamic,static} flink-shaded-swagger "${zk[@]}"

# Use one relocated Jackson implementation for all consumers.
schema=flink-shaded-jackson-parent/flink-shaded-jackson-module-jsonSchema-2
jsonpath=flink-shaded-jackson-parent/flink-shaded-jsonpath
%pom_xpath_inject pom:artifactSet '<excludes><exclude>com.fasterxml.jackson.core:*</exclude></excludes>' "$schema"
%pom_add_dep "org.apache.flink:flink-shaded-jackson:$jackson_version-%{version}" "$schema" "$jsonpath" flink-shaded-swagger "${zk[@]}"

# The reactor uses the distribution's unrelocated APIs on the class path.
%pom_xpath_inject pom:artifactSet '<includes><include>io.swagger.core.v3:*</include></includes>' flink-shaded-swagger
%pom_add_dep jakarta.validation:jakarta.validation-api flink-shaded-swagger
%pom_add_dep jakarta.xml.bind:jakarta.xml.bind-api flink-shaded-swagger
%pom_add_dep org.apache.commons:commons-lang3 flink-shaded-swagger
# Swagger 3 exposes Jackson 3 types in the model resolver API.
%pom_add_dep tools.jackson.core:jackson-databind flink-shaded-swagger
%pom_add_dep tools.jackson.dataformat:jackson-dataformat-yaml flink-shaded-swagger
%pom_add_dep net.minidev:json-smart "$jsonpath"
%pom_add_dep org.slf4j:slf4j-api "$jsonpath" flink-shaded-swagger flink-shaded-netty-4 "${zk[@]}"
%pom_add_dep commons-io:commons-io "${zk[@]}"

# Netty already carries private JCTools classes. Keep ZooKeeper's JSON
# support on the same relocated Jackson API as the other modules.
%pom_xpath_inject pom:artifactSet '
  <excludes>
    <exclude>org.apache.flink:flink-shaded-jackson</exclude>
    <exclude>commons-io:commons-io</exclude>
    <exclude>org.jctools:jctools-core</exclude>
    <exclude>org.slf4j:slf4j-api</exclude>
  </excludes>' flink-shaded-zookeeper-parent
%pom_xpath_inject pom:configuration/pom:relocations '
  <relocation>
    <pattern>com.fasterxml.jackson</pattern>
    <shadedPattern>${shading.prefix}.jackson2.com.fasterxml.jackson</shadedPattern>
  </relocation>' flink-shaded-zookeeper-parent

# Relocate the Linux native resources alongside the Java packages. The
# distribution provides one classifier for the target architecture.
%pom_remove_plugin :maven-dependency-plugin flink-shaded-netty-tcnative-dynamic
%pom_xpath_inject "pom:dependency[pom:artifactId='netty-tcnative']" '<classifier>linux-%{_target_cpu}</classifier>' flink-shaded-netty-tcnative-dynamic
%pom_xpath_inject "pom:dependency[pom:artifactId='netty-tcnative-boringssl-static']" '<classifier>linux-%{_target_cpu}</classifier>' flink-shaded-netty-tcnative-static
%pom_remove_plugin :maven-antrun-plugin flink-shaded-netty-4 flink-shaded-netty-tcnative-{dynamic,static}
%pom_xpath_inject "pom:configuration/pom:relocations" '
  <relocation>
    <pattern>META-INF/native/libnetty</pattern>
    <shadedPattern>META-INF/native/liborg_apache_flink_shaded_netty4_netty</shadedPattern>
  </relocation>' flink-shaded-netty-4 flink-shaded-netty-tcnative-{dynamic,static}

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
