# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           protoc-jar-maven-plugin
Version:        3.11.4
Release:        %autorelease
Summary:        Maven plugin for generating code from Protocol Buffers definitions
License:        Apache-2.0
URL:            https://github.com/os72/protoc-jar-maven-plugin
VCS:            git:https://github.com/os72/%{name}.git
#!RemoteAsset:  sha256:bfb44e0ffdbea21ad120945e518a167ffce58bdec778ec7ff0d19350b66d839d
Source0:        https://codeload.github.com/os72/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:f0cb38c9895e3a9abd486e9b071cb5fee6234e14d9dde4425ca54bcd43b12995
Source1:        https://codeload.github.com/os72/protoc-jar/tar.gz/refs/tags/v%{version}#/protoc-jar-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Recognize the architecture reported by the RISC-V JDK.
Patch1000:      1000-detect-riscv64.patch
# Use installed protobuf compilers and their standard includes.
Patch2000:      2000-use-installed-protoc.patch
# Exercise native compiler selection in the upstream offline tests.
Patch2001:      2001-test-installed-compilers.patch
# Match the actual classifiers in the upstream snapshot metadata.
Patch2002:      2002-test-snapshot-classifiers.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8
BuildOption(build):  -Dit-plugin.version=%{version}

BuildRequires:  grpc-java-compiler
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  protobuf-2-compiler
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.protobuf:protobuf-javalite)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-tools-java)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)

%description
This Maven plugin invokes protoc to generate source files and descriptors
from Protocol Buffers definitions. It can also invoke protoc plugins such
as the gRPC Java generator.

%package -n protoc-jar
Summary:        Java API and command line interface for the Protocol Buffers compiler
License:        Apache-2.0 AND BSD-3-Clause
Requires:       protobuf-devel

%description -n protoc-jar
The protoc-jar library runs the system Protocol Buffers compiler from Java
and supports relocation of generated Java code.

%prep
%setup -q -c
mv %{name}-%{version} plugin
# Leave the prebuilt native compilers in bin/ out of the build tree.
mkdir protoc-jar
tar -xf %{SOURCE1} -C protoc-jar --strip-components=1 \
    protoc-jar-%{version}/{src,pom.xml,LICENSE,README.md}
sed -i 's/[[:blank:]]*$//' \
    protoc-jar/src/main/java/com/github/os72/protocjar/Protoc.java \
    protoc-jar/src/test/java/com/github/os72/protocjar/ProtocTest.java \
    plugin/src/main/java/com/github/os72/protocjar/maven/ProtocJarMojo.java
%autopatch -p1

%pom_xpath_inject 'pom:parent' '<relativePath/>' protoc-jar plugin
%pom_remove_plugin :maven-assembly-plugin protoc-jar plugin
%pom_remove_plugin :maven-compiler-plugin protoc-jar plugin
%pom_remove_plugin :maven-source-plugin protoc-jar plugin
%pom_remove_plugin :maven-javadoc-plugin protoc-jar plugin
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin protoc-jar '
  <configuration><archive><manifest>
    <mainClass>com.github.os72.protocjar.Protoc</mainClass>
  </manifest></archive></configuration>'
%pom_change_dep org.apache.maven:maven-plugin-api :::provided plugin
%pom_change_dep org.apache.maven:maven-project org.apache.maven:maven-core::provided plugin
%pom_add_dep org.apache.maven:maven-compat::provided plugin

# The Takari launchers download Maven. Build the same six projects with
# the plugin from this reactor and the installed native generators.
%pom_remove_plugin :takari-lifecycle-plugin plugin
%pom_remove_dep :takari-plugin-integration-testing plugin
mkdir plugin/src/it
mv plugin/src/test/java/com/github/os72/protocjar/maven/Mojo*Test.java plugin/src/it/
tests=plugin/src/test/projects
%pom_xpath_remove 'pom:protocVersion' "$tests/basic-test" "$tests/javalite-test"
# New protoc releases reject the Java lite option on the Python target.
%pom_xpath_remove 'pom:outputTarget[pom:type="python"]/pom:outputOptions' "$tests/javalite-test"
%pom_xpath_replace 'pom:protocArtifact' '<protocCommand>%{_bindir}/protoc</protocCommand>' "$tests/grpc-test"
%pom_xpath_replace 'pom:pluginArtifact' '<pluginPath>%{_bindir}/protoc-gen-grpc-java</pluginPath>' "$tests/grpc-test"

# Relocate the installed runtime for the upstream shading test.
runtime=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.protobuf:protobuf-java)')
prefix=com.github.os72.protobuf_$(echo "$runtime" | tr . _)
mkdir shaded-runtime
cat > shaded-runtime/pom.xml <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.github.os72</groupId>
  <artifactId>shaded-runtime</artifactId>
  <version>%{version}</version>
</project>
POM
%pom_add_dep com.google.protobuf:protobuf-java shaded-runtime
%pom_add_plugin org.apache.maven.plugins:maven-shade-plugin shaded-runtime "
  <executions><execution>
    <phase>package</phase>
    <goals><goal>shade</goal></goals>
    <configuration>
      <createDependencyReducedPom>false</createDependencyReducedPom>
      <relocations><relocation>
        <pattern>com.google.protobuf</pattern>
        <shadedPattern>$prefix</shadedPattern>
      </relocation></relocations>
    </configuration>
  </execution></executions>"
%pom_change_dep 'com.github.os72:protobuf-java-shaded-${protobuf.version}' com.github.os72:shaded-runtime:%{version} "$tests/shading-test"
%pom_xpath_set 'pom:properties/pom:protobuf.version' "$runtime" "$tests/shading-test"
%pom_xpath_inject 'pom:execution/pom:configuration' '<protocCommand>%{_bindir}/protoc</protocCommand>' "$tests/shading-test"

cat > pom.xml <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.github.os72</groupId>
  <artifactId>protoc-jar-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>protoc-jar</module>
    <module>plugin</module>
    <module>$tests/basic-test</module>
    <module>$tests/grpc-test</module>
    <module>$tests/import-test</module>
    <module>$tests/javalite-test</module>
    <module>$tests/mvn-compile-test</module>
    <module>shaded-runtime</module>
    <module>$tests/shading-test</module>
  </modules>
</project>
POM

%mvn_package :protoc-jar-reactor __noinstall
%mvn_package :shaded-runtime __noinstall
%mvn_package 'com.github.os72:*-test' __noinstall
%mvn_package :protoc-jar protoc-jar

%files -f .mfiles
%doc plugin/README.md
%license plugin/LICENSE

%files -n protoc-jar -f .mfiles-protoc-jar
%doc protoc-jar/README.md
%license protoc-jar/LICENSE

%changelog
%autochangelog
