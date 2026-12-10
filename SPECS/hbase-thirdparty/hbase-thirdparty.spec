# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hbase-thirdparty
Version:        4.1.14
Release:        %autorelease
Summary:        Apache HBase shaded third-party artifacts
License:        Apache-2.0
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase-thirdparty.git
#!RemoteAsset:  sha256:6e0c6cc3d685a5c6e85acaae555127a846a8c3c136c55fc0d314418df0b1f290
Source0:        https://archive.apache.org/dist/hbase/hbase-thirdparty-%{version}/hbase-thirdparty-%{version}-src.tar.gz
Source1:        LICENSE.txt
Source2:        NOTICE.txt
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.code.gson:gson) = 2.9.0
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(com.google.protobuf:protobuf-java) = 4.34.0
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util) = 4.34.0
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17

%description
Shaded third-party artifacts used by Apache HBase. This bootstrap package
builds the protobuf, Netty, and miscellaneous shaded artifacts from
source-built openRuyi dependencies. The Thrift, Jetty, Jersey, Jackson JAX-RS,
no-op HTrace, and unsafe modules remain outside this reduced reactor.

%prep
%autosetup -n hbase-thirdparty-%{version}
cp -p %{SOURCE1} LICENSE.txt
cp -p %{SOURCE2} NOTICE.txt

cat > pom.xml <<'POMROOT'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.hbase.thirdparty</groupId>
  <artifactId>hbase-thirdparty</artifactId>
  <version>4.1.14</version>
  <packaging>pom</packaging>
  <modules>
    <module>hbase-shaded-protobuf</module>
    <module>hbase-shaded-netty</module>
    <module>hbase-shaded-miscellaneous</module>
    <module>hbase-shaded-gson</module>
    <module>hbase-unsafe</module>
  </modules>
  <properties>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    <maven.compiler.release>11</maven.compiler.release>
  </properties>
</project>
POMROOT

mkdir -p hbase-shaded-protobuf hbase-shaded-netty hbase-shaded-miscellaneous

cat > hbase-shaded-protobuf/pom.xml <<'POMPB'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.apache.hbase.thirdparty</groupId>
    <artifactId>hbase-thirdparty</artifactId>
    <version>4.1.14</version>
  </parent>
  <artifactId>hbase-shaded-protobuf</artifactId>
  <dependencies>
    <dependency>
      <groupId>com.google.protobuf</groupId>
      <artifactId>protobuf-java</artifactId>
      <version>4.34.0</version>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-shade-plugin</artifactId>
        <version>3.6.2</version>
        <executions>
          <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
            <configuration>
              <artifactSet>
                <includes><include>com.google.protobuf:protobuf-java</include></includes>
              </artifactSet>
              <relocations>
                <relocation>
                  <pattern>com.google.protobuf</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.com.google.protobuf</shadedPattern>
                </relocation>
                <relocation>
                  <pattern>google.protobuf</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.google.protobuf</shadedPattern>
                </relocation>
              </relocations>
            </configuration>
          </execution>
        </executions>
      </plugin>
    </plugins>
  </build>
</project>
POMPB

cat > hbase-shaded-netty/pom.xml <<'POMNETTY'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.apache.hbase.thirdparty</groupId>
    <artifactId>hbase-thirdparty</artifactId>
    <version>4.1.14</version>
  </parent>
  <artifactId>hbase-shaded-netty</artifactId>
  <dependencies>
    <dependency>
      <groupId>io.netty</groupId>
      <artifactId>netty-all</artifactId>
      <version>4.2.7.Final</version>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-shade-plugin</artifactId>
        <version>3.6.2</version>
        <executions>
          <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
            <configuration>
              <artifactSet>
                <includes><include>io.netty:netty-all</include></includes>
              </artifactSet>
              <relocations>
                <relocation>
                  <pattern>io.netty</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.io.netty</shadedPattern>
                </relocation>
              </relocations>
              <transformers>
                <transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
              </transformers>
            </configuration>
          </execution>
        </executions>
      </plugin>
    </plugins>
  </build>
</project>
POMNETTY

cat > hbase-shaded-miscellaneous/pom.xml <<'POMMISC'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.apache.hbase.thirdparty</groupId>
    <artifactId>hbase-thirdparty</artifactId>
    <version>4.1.14</version>
  </parent>
  <artifactId>hbase-shaded-miscellaneous</artifactId>
  <dependencies>
    <dependency>
      <groupId>com.google.guava</groupId>
      <artifactId>guava</artifactId>
      <version>33.4.8-jre</version>
    </dependency>
    <dependency>
      <groupId>com.google.code.gson</groupId>
      <artifactId>gson</artifactId>
      <version>2.9.0</version>
    </dependency>
    <dependency>
      <groupId>com.google.protobuf</groupId>
      <artifactId>protobuf-java-util</artifactId>
      <version>4.34.0</version>
    </dependency>
    <dependency>
      <groupId>commons-cli</groupId>
      <artifactId>commons-cli</artifactId>
      <version>1.10.0</version>
    </dependency>
    <dependency>
      <groupId>org.apache.commons</groupId>
      <artifactId>commons-collections4</artifactId>
      <version>4.4</version>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-shade-plugin</artifactId>
        <version>3.6.2</version>
        <executions>
          <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
            <configuration>
              <artifactSet>
                <includes>
                  <include>com.google.guava:guava</include>
                  <include>com.google.code.gson:gson</include>
                  <include>com.google.protobuf:protobuf-java-util</include>
                  <include>commons-cli:commons-cli</include>
                  <include>org.apache.commons:commons-collections4</include>
                </includes>
              </artifactSet>
              <relocations>
                <relocation>
                  <pattern>com.google.common</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.com.google.common</shadedPattern>
                </relocation>
                <relocation>
                  <pattern>com.google.gson</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.com.google.gson</shadedPattern>
                </relocation>
                <relocation>
                  <pattern>com.google.protobuf</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.com.google.protobuf</shadedPattern>
                </relocation>
                <relocation>
                  <pattern>org.apache.commons</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.org.apache.commons</shadedPattern>
                </relocation>
              </relocations>
              <transformers>
                <transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
              </transformers>
            </configuration>
          </execution>
        </executions>
      </plugin>
    </plugins>
  </build>
</project>
POMMISC

cat > hbase-shaded-gson/pom.xml <<'POMGSON'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.apache.hbase.thirdparty</groupId>
    <artifactId>hbase-thirdparty</artifactId>
    <version>4.1.14</version>
  </parent>
  <artifactId>hbase-shaded-gson</artifactId>
  <dependencies>
    <dependency>
      <groupId>com.google.code.gson</groupId>
      <artifactId>gson</artifactId>
      <version>2.9.0</version>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-shade-plugin</artifactId>
        <version>3.6.2</version>
        <executions>
          <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
            <configuration>
              <artifactSet>
                <includes><include>com.google.code.gson:gson</include></includes>
              </artifactSet>
              <relocations>
                <relocation>
                  <pattern>com.google.gson</pattern>
                  <shadedPattern>org.apache.hbase.thirdparty.com.google.gson</shadedPattern>
                </relocation>
              </relocations>
            </configuration>
          </execution>
        </executions>
      </plugin>
    </plugins>
  </build>
</project>
POMGSON

cat > hbase-unsafe/pom.xml <<'POMUNSAFE'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.apache.hbase.thirdparty</groupId>
    <artifactId>hbase-thirdparty</artifactId>
    <version>4.1.14</version>
  </parent>
  <artifactId>hbase-unsafe</artifactId>
  <dependencies>
    <dependency>
      <groupId>org.slf4j</groupId>
      <artifactId>slf4j-api</artifactId>
      <version>2.0.17</version>
    </dependency>
  </dependencies>
</project>
POMUNSAFE

%build
%mvn_build -j -f -- -Dmaven.test.skip=true

%install
%mvn_install

%check
jar tf hbase-shaded-protobuf/target/hbase-shaded-protobuf-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/com/google/protobuf/Message.class'
jar tf hbase-shaded-netty/target/hbase-shaded-netty-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/io/netty/channel/Channel.class'
jar tf hbase-shaded-miscellaneous/target/hbase-shaded-miscellaneous-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/com/google/common/collect/ImmutableList.class'
jar tf hbase-shaded-miscellaneous/target/hbase-shaded-miscellaneous-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/org/apache/commons/collections4/IterableUtils.class'
jar tf hbase-shaded-gson/target/hbase-shaded-gson-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/com/google/gson/Gson.class'
jar tf hbase-unsafe/target/hbase-unsafe-%{version}.jar | grep -F 'org/apache/hadoop/hbase/unsafe/HBaseUnsafeInternal.class'

%files -f .mfiles
%doc NOTICE.txt
%license LICENSE.txt

%changelog
%autochangelog
