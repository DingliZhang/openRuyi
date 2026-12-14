# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Hive uses the test classifier even when the client suite is not run.
%bcond tests 0

Name:           kafka
Version:        3.9.1
Release:        %autorelease
Summary:        Apache Kafka client libraries
License:        Apache-2.0
URL:            https://kafka.apache.org/
VCS:            git:https://github.com/apache/kafka.git
#!RemoteAsset:  sha256:91528c2a8bca126f5391d6a915523350359e35cca48eefe826643eb85165deef
Source0:        https://codeload.github.com/apache/kafka/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:700d6f1633ab96418ef99e5b24ecb043fe20521535989eb7ae1ebf92eda0103e
Source1:        https://maven.aliyun.com/repository/central/org/apache/kafka/kafka-clients/%{version}/kafka-clients-%{version}.pom
Patch1000:      1000-use-sha256-for-test-certificates.patch
Patch1001:      1001-stabilize-compressed-record-test-data.patch
Patch1002:      1002-prepare-responses-before-consumer-starts.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -i -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8
%if %{with tests}
BuildOption(build):  -Djvm=%{_jvmdir}/java-21-openjdk/bin/java
%else
BuildOption(build):  -DskipTests
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.opentelemetry.proto:opentelemetry-proto)
BuildRequires:  mvn(net.jqwik:jqwik-api)
BuildRequires:  mvn(net.sourceforge.argparse4j:argparse4j)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.bitbucket.b_c:jose4j)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.lz4:lz4-java)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
%if %{with tests}
BuildRequires:  java-21-openjdk-headless
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
%endif

%description
Apache Kafka provides a distributed event streaming platform. This
source package builds its client libraries and protocol test fixtures.

%package clients
Summary:        Apache Kafka producer, consumer and administration clients
Provides:       bundled(opentelemetry-proto)
Provides:       bundled(protobuf-java)

%description clients
Java libraries for publishing records, consuming topics and administering
Apache Kafka clusters.

%package clients-test
Summary:        Test utilities for Apache Kafka clients
Requires:       %{name}-clients = %{version}-%{release}
# The test jar is unshaded and uses the public telemetry model.
Requires:       mvn(ch.qos.reload4j:reload4j)
Requires:       mvn(com.fasterxml.jackson.core:jackson-databind)
Requires:       mvn(io.opentelemetry.proto:opentelemetry-proto)
Requires:       mvn(net.jqwik:jqwik-api)
Requires:       mvn(org.bitbucket.b_c:jose4j)
Requires:       mvn(org.bouncycastle:bcpkix-jdk18on)
Requires:       mvn(org.junit.jupiter:junit-jupiter)
Requires:       mvn(org.mockito:mockito-junit-jupiter)

%description clients-test
The Kafka client test artifact provides protocol fixtures, test clients
and utilities used by downstream integration tests.

%prep
%autosetup -p1
find . -name '*.jar' -delete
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
%mvn_package :kafka-clients:jar:test: kafka-clients-test
%mvn_package :kafka-clients kafka-clients

%pom_add_dep net.sourceforge.argparse4j:argparse4j generator
%pom_add_dep com.fasterxml.jackson.core:jackson-databind generator
%pom_add_dep com.fasterxml.jackson.datatype:jackson-datatype-jdk8 generator
%pom_add_dep org.junit.jupiter:junit-jupiter:any:test generator
%pom_add_dep org.junit.platform:junit-platform-launcher:any:test generator

# The two message generation tasks in build.gradle use the same compiled
# generator. Only the production messages contribute to ApiMessageType.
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
          <java classname="org.apache.kafka.message.MessageGenerator" fork="true" failonerror="true">
            <classpath refid="maven.runtime.classpath"/>
            <arg line="-p org.apache.kafka.common.message"/>
            <arg line="-o ../clients/src/test/java/org/apache/kafka/common/message"/>
            <arg line="-i ../clients/src/test/resources/common/message"/>
            <arg line="-m MessageDataGenerator JsonConverterGenerator"/>
          </java>
        </target>
      </configuration>
    </execution>
  </executions>'

# The publication POM lists the external Gradle runtime dependencies.
%pom_xpath_set 'pom:dependency/pom:scope[.="runtime"]' compile clients
%pom_add_dep io.opentelemetry.proto:opentelemetry-proto clients
%pom_add_dep com.google.protobuf:protobuf-java clients
%pom_add_dep com.fasterxml.jackson.core:jackson-databind:any:provided clients
%pom_add_dep com.fasterxml.jackson.datatype:jackson-datatype-jdk8:any:provided clients
%pom_add_dep org.bitbucket.b_c:jose4j:any:provided clients
%pom_add_dep ch.qos.reload4j:reload4j:any:test clients
%pom_add_dep net.jqwik:jqwik-api:any:test clients
%pom_add_dep org.bouncycastle:bcpkix-jdk18on:any:test clients
%pom_add_dep org.junit.jupiter:junit-jupiter:any:test clients
%pom_add_dep org.junit.platform:junit-platform-launcher:any:test clients
%pom_add_dep org.mockito:mockito-inline:any:test clients
%pom_add_dep org.mockito:mockito-junit-jupiter:any:test clients
%pom_add_dep org.slf4j:slf4j-reload4j:any:test clients

# The release tag points to f745dfdcee2b9851204ddbbcd423626ab87294bc.
cat > clients/kafka-version.properties <<'VERSION'
commitId=f745dfdcee2b9851
version=%{version}
VERSION
# The upstream shadowJar task adds this file only to the packaged client.
# AppInfoParserTest exercises the fallback used in the source tree.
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
cp -p LICENSE NOTICE clients/src/test/resources/

%if %{with tests}
# DIGEST-MD5 uses the reverse name on the server and the connect name on
# the client. Make the loopback address resolve to localhost on both ends.
echo "127.0.0.1 localhost localhost.localdomain $(uname -n)" > clients/test.hosts
echo "::1 localhost localhost6" >> clients/test.hosts

# Follow the upstream test VM options for JDK 16 and later.
%pom_add_plugin :maven-surefire-plugin clients '
  <configuration>
    <argLine>
      -Xmx2g -Xss4m -XX:ActiveProcessorCount=4 -XX:+UseParallelGC
      -Djdk.net.hosts.file=${project.basedir}/test.hosts
      -javaagent:%{_javadir}/byte-buddy/byte-buddy-agent.jar
      --add-opens=java.base/java.io=ALL-UNNAMED
      --add-opens=java.base/java.lang=ALL-UNNAMED
      --add-opens=java.base/java.nio=ALL-UNNAMED
      --add-opens=java.base/java.nio.file=ALL-UNNAMED
      --add-opens=java.base/java.util=ALL-UNNAMED
      --add-opens=java.base/java.util.concurrent=ALL-UNNAMED
      --add-opens=java.base/java.util.regex=ALL-UNNAMED
      --add-opens=java.base/java.util.stream=ALL-UNNAMED
      --add-opens=java.base/java.text=ALL-UNNAMED
      --add-opens=java.base/java.time=ALL-UNNAMED
      --add-opens=java.security.jgss/sun.security.krb5=ALL-UNNAMED
    </argLine>
  </configuration>
  <!-- Run the memory-intensive fetch and assignment tests and consumers
       with long-lived polling threads in separate JVMs. -->
  <executions>
    <execution>
      <id>default-test</id>
      <configuration>
        <excludes>
          <exclude>**/FetcherTest.java</exclude>
          <exclude>**/KafkaConsumerTest.java</exclude>
          <exclude>**/KafkaShareConsumerMetricsTest.java</exclude>
          <exclude>**/StickyAssignorTest.java</exclude>
          <exclude>**/CooperativeStickyAssignorTest.java</exclude>
        </excludes>
      </configuration>
    </execution>
    <execution>
      <id>consumer</id>
      <goals><goal>test</goal></goals>
      <configuration>
        <includes>
          <include>**/FetcherTest.java</include>
          <include>**/KafkaConsumerTest.java</include>
          <include>**/KafkaShareConsumerMetricsTest.java</include>
          <include>**/StickyAssignorTest.java</include>
          <include>**/CooperativeStickyAssignorTest.java</include>
        </includes>
        <reuseForks>false</reuseForks>
      </configuration>
    </execution>
  </executions>'
%endif
%pom_add_plugin :maven-jar-plugin clients '
  <executions>
    <execution>
      <goals><goal>test-jar</goal></goals>
      <configuration>
        <classifier>test</classifier>
        <excludes><exclude>junit-platform.properties</exclude></excludes>
      </configuration>
    </execution>
  </executions>'
# KIP-714 places the telemetry protocol and protobuf runtime in private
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
        </relocations>
      </configuration>
    </execution>
  </executions>'

%build -a
# The published POM only exposes dependencies outside the shaded namespace.
%mvn_artifact %{SOURCE1} clients/target/kafka-clients-%{version}.jar
%mvn_artifact org.apache.kafka:kafka-clients:jar:test:%{version} clients/target/kafka-clients-%{version}-test.jar

%files clients -f .mfiles-kafka-clients
%doc README.md
%license LICENSE NOTICE

%files clients-test -f .mfiles-kafka-clients-test
%license LICENSE NOTICE

%changelog
%autochangelog
