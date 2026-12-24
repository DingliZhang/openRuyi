# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           avro-1.11
Version:        1.11.5
Release:        %autorelease
Summary:        Apache Avro 1.11 compatibility libraries and code generator
License:        Apache-2.0
URL:            https://avro.apache.org/
VCS:            git:https://github.com/apache/avro.git
#!RemoteAsset:  sha256:cba7dd3110ae871a8c11078c51549f65abf9e694aea40786edbdedecb7fae08d
Source0:        https://archive.apache.org/dist/avro/avro-%{version}/avro-src-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Run the compiler escaping regression test with JUnit 4.
Patch2000:      2000-use-junit4-message-arguments-in-compiler-test.patch
# Emit a plain file header instead of unattached Javadoc.
Patch2001:      2001-write-generated-header-as-block-comment.patch

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.apache:apache:pom:29)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%description
Avro 1.11 libraries, compiler and Maven plugin for Hadoop and projects
using its 1.11 serialization APIs.

%package tests
Summary:        Test fixtures for the Avro and Trevni integration modules
Requires:       %{name} = %{version}-%{release}

%description tests
Compiled test fixtures for applications using Avro and Trevni 1.11.

%prep
%autosetup -n avro-src-%{version} -p1

# Avoid build cache, release, formatting, and audit plugins in the RPM build.
rm -f .mvn/extensions.xml
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-checkstyle-plugin lang/java
%pom_remove_plugin :spotless-maven-plugin lang/java
%pom_remove_plugin :cyclonedx-maven-plugin lang/java

# Plugin tests use AbstractMojoTestCase and MavenProjectStub from the
# harness. Maven Plugin Testing 3.5 no longer ships the unused tools module.
%pom_remove_dep org.apache.maven.plugin-testing:maven-plugin-testing-tools lang/java/maven-plugin

# Hadoop needs this compiler before it can provide hadoop-client.
# Hive and Spark use the MapReduce, RPC and tools modules built by avro.
%pom_disable_module perf lang/java
%pom_disable_module archetypes lang/java
for module in ipc ipc-jetty ipc-netty tools mapred protobuf thrift grpc; do
    %pom_disable_module "$module" lang/java
done
%pom_disable_module avro lang/java/trevni
%pom_disable_module doc lang/java/trevni

# Generate the same IDL parser with the JavaCC release installed by RPM.
%pom_remove_plugin org.javacc.plugin:javacc-maven-plugin lang/java/compiler

%build -p
%mvn_compat_version 'org.apache.avro:*' %{version}
%mvn_package :avro:jar:tests: tests
%mvn_package :trevni-core:jar:tests: tests
%mvn_package :avro-integration-test __noinstall
%mvn_package :avro-codegen-test __noinstall
%mvn_package :avro-test-custom-conversions __noinstall
javacc_dir=lang/java/compiler/target/generated-sources/javacc/org/apache/avro/compiler/idl
install -d "$javacc_dir"
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc -OUTPUT_DIRECTORY="$javacc_dir" \
    lang/java/compiler/src/main/javacc/org/apache/avro/compiler/idl/idl.jj

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%files tests -f .mfiles-tests
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
