# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The normal OpenTelemetry build requires gRPC, Netty and Log4j.
# Log4j in turn needs this client for its Kafka appender.
%bcond bootstrap 1
%global proto_version 1.5.0

Name:           kafka
Version:        4.4.0
Release:        %autorelease
Summary:        Apache Kafka client libraries
License:        Apache-2.0
URL:            https://kafka.apache.org/
VCS:            git:https://github.com/apache/kafka.git
#!RemoteAsset:  sha256:e4095bf81c882d86cf7ba3023d06e0a32f57b156ad7e4dc98d0615bbfff834f1
Source0:        https://codeload.github.com/apache/kafka/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:498b1e979686631fddda3baba1f19322cb59e4f1664c875c05342ac16d61d016
Source1:        https://maven.aliyun.com/repository/central/org/apache/kafka/kafka-clients/%{version}/kafka-clients-%{version}.pom
#!RemoteAsset:  sha256:08f40636adbc5f33d2084bd8e7b64e491dd0239d1a95021dbffbdf1ca8cea454
Source2:        https://codeload.github.com/open-telemetry/opentelemetry-proto/tar.gz/refs/tags/v%{proto_version}#/opentelemetry-proto-v%{proto_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -i
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(commons-net:commons-net)
%if %{with bootstrap}
BuildRequires:  protobuf-devel
%else
BuildRequires:  mvn(io.opentelemetry.proto:opentelemetry-proto)
%endif
BuildRequires:  mvn(net.sourceforge.argparse4j:argparse4j)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.bitbucket.b_c:jose4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%description
Apache Kafka provides a distributed event streaming platform. This
package provides its Java client libraries and generated protocol messages.

%package clients
Summary:        Apache Kafka producer, consumer and administration clients
Provides:       bundled(opentelemetry-proto)
Provides:       bundled(protobuf-java)

%description clients
Java libraries for publishing records, consuming topics and administering
Apache Kafka clusters.

%prep
%autosetup -a 2
find . -name '*.jar' -delete
# The Git-based schema evolution checker is separate from message generation.
rm -r generator/src/main/java/org/apache/kafka/message/checker
cp -p opentelemetry-proto-%{proto_version}/LICENSE LICENSE-opentelemetry-proto
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.kafka</groupId>
  <artifactId>kafka-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>generator</module>
    <module>clients</module>
  </modules>
</project>
POM
cat > generator/pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.kafka</groupId>
  <artifactId>kafka-generator</artifactId>
  <version>%{version}</version>
</project>
POM
cp -p %{SOURCE1} clients/pom.xml
%mvn_package :kafka-clients kafka-clients

%pom_add_dep net.sourceforge.argparse4j:argparse4j generator
%pom_add_dep com.fasterxml.jackson.core:jackson-databind generator
%pom_add_dep com.fasterxml.jackson.datatype:jackson-datatype-jdk8 generator

# Generate the client protocol classes and ApiMessageType from the main schemas.
%pom_add_plugin :maven-antrun-plugin generator '
  <executions>
    <execution>
      <id>generate-protocol-messages</id>
      <phase>process-classes</phase>
      <goals><goal>run</goal></goals>
      <configuration>
        <target>
          <java classname="org.apache.kafka.message.MessageGenerator" fork="true" failonerror="true">
            <classpath refid="maven.runtime.classpath"/>
            <arg line="-p org.apache.kafka.common.message"/>
            <arg line="-o ../clients/src/main/java/org/apache/kafka/common/message"/>
            <arg line="-i ../clients/src/main/resources/common/message"/>
            <arg line="-t ApiMessageTypeGenerator -m MessageDataGenerator JsonConverterGenerator"/>
          </java>
        </target>
      </configuration>
    </execution>
  </executions>'

# The publication POM lists the external Gradle runtime dependencies.
%pom_xpath_set 'pom:dependency/pom:scope[.="runtime"]' compile clients
%if %{without bootstrap}
%pom_add_dep io.opentelemetry.proto:opentelemetry-proto clients
%endif
%pom_add_dep com.google.protobuf:protobuf-java clients
%pom_add_dep commons-net:commons-net clients
%pom_add_dep com.fasterxml.jackson.core:jackson-databind:any:provided clients
%pom_add_dep com.fasterxml.jackson.datatype:jackson-datatype-jdk8:any:provided clients
%pom_add_dep org.bitbucket.b_c:jose4j:any:provided clients

# The release tag points to 1156b2752aaa28eafc0b4c4d387e63356793268d.
cat > clients/kafka-version.properties <<'VERSION'
commitId=1156b2752aaa28ea
version=%{version}
VERSION
# The upstream shadowJar task adds this file only to the packaged client.
%pom_add_plugin :maven-antrun-plugin clients '
  <executions>
    <execution>
      <id>version-file</id>
      <phase>prepare-package</phase>
      <goals><goal>run</goal></goals>
      <configuration>
        <target>
          <copy file="kafka-version.properties" todir="target/classes/kafka"/>
        </target>
      </configuration>
    </execution>
  </executions>'
cp -p LICENSE NOTICE clients/src/main/resources/

# The client keeps telemetry, protobuf and Commons Net in private
# packages. Keep the four external dependencies on the application class path.
%pom_add_plugin :maven-shade-plugin clients '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <artifactSet>
          <includes>
            <include>com.google.protobuf:protobuf-java</include>
            <include>commons-net:commons-net</include>
            <include>io.opentelemetry.proto:opentelemetry-proto</include>
          </includes>
        </artifactSet>
        <filters>
          <filter>
            <artifact>*:*</artifact>
            <excludes>
              <exclude>**/*.proto</exclude>
              <exclude>module-info.class</exclude>
              <exclude>META-INF/versions/*/module-info.class</exclude>
            </excludes>
          </filter>
        </filters>
        <relocations>
          <relocation>
            <pattern>io.opentelemetry.proto</pattern>
            <shadedPattern>org.apache.kafka.shaded.io.opentelemetry.proto</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.protobuf</pattern>
            <shadedPattern>org.apache.kafka.shaded.com.google.protobuf</shadedPattern>
          </relocation>
          <relocation>
            <pattern>org.apache.commons.net</pattern>
            <shadedPattern>org.apache.kafka.shaded.org.apache.commons.net</shadedPattern>
          </relocation>
        </relocations>
      </configuration>
    </execution>
  </executions>'

%if %{with bootstrap}
%build -p
# Kafka shades the message classes and does not call the gRPC services.
proto=opentelemetry-proto-%{proto_version}
protoc -I "$proto" --java_out=clients/src/main/java \
    $(find "$proto/opentelemetry" -name '*.proto' | sort)
%endif

%build -a
# The published POM only exposes dependencies outside the shaded namespace.
%mvn_artifact %{SOURCE1} clients/target/kafka-clients-%{version}.jar

%files clients -f .mfiles-kafka-clients
%doc README.md
%license LICENSE NOTICE
%license LICENSE-opentelemetry-proto

%changelog
%autochangelog
