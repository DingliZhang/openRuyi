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
BuildRequires:  mvn(org.apache.thrift:libthrift) = 0.23.0
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-security) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-io) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-jmx) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-xml) = 9.4.58.v20250814
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-jaxb) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2) = 2.46
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 1.3.5
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api) = 2.0.2
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(org.glassfish.hk2.external:jakarta.inject) = 2.6.1
BuildRequires:  mvn(org.glassfish.hk2:hk2-api) = 2.6.1
BuildRequires:  mvn(org.glassfish.hk2:hk2-utils) = 2.6.1
BuildRequires:  mvn(org.glassfish.hk2:hk2-locator) = 2.6.1
BuildRequires:  mvn(org.javassist:javassist) = 3.30.2.GA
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
builds the protobuf, Netty, miscellaneous, Thrift, Jetty, and Jersey shaded
artifacts from source-built openRuyi dependencies. The Jackson JAX-RS provider
and no-op HTrace modules remain outside this reduced reactor.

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
    <module>hbase-shaded-thrift</module>
    <module>hbase-shaded-jetty</module>
    <module>hbase-shaded-jersey</module>
    <module>hbase-unsafe</module>
  </modules>
  <properties>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    <maven.compiler.release>11</maven.compiler.release>
  </properties>
</project>
POMROOT

mkdir -p hbase-shaded-protobuf hbase-shaded-netty hbase-shaded-miscellaneous hbase-shaded-thrift hbase-shaded-jetty hbase-shaded-jersey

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


cat > hbase-shaded-thrift/pom.xml <<'POMTHRIFT'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent><groupId>org.apache.hbase.thirdparty</groupId><artifactId>hbase-thirdparty</artifactId><version>4.1.14</version></parent>
  <artifactId>hbase-shaded-thrift</artifactId>
  <dependencies>
    <dependency><groupId>org.apache.thrift</groupId><artifactId>libthrift</artifactId><version>0.23.0</version></dependency>
  </dependencies>
  <build><plugins><plugin>
    <groupId>org.apache.maven.plugins</groupId><artifactId>maven-shade-plugin</artifactId><version>3.6.2</version>
    <executions><execution><phase>package</phase><goals><goal>shade</goal></goals><configuration>
      <artifactSet><includes><include>org.apache.thrift:libthrift</include></includes></artifactSet>
      <relocations><relocation><pattern>org.apache.thrift</pattern><shadedPattern>org.apache.hbase.thirdparty.org.apache.thrift</shadedPattern></relocation></relocations>
      <transformers><transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/></transformers>
    </configuration></execution></executions>
  </plugin></plugins></build>
</project>
POMTHRIFT

cat > hbase-shaded-jetty/pom.xml <<'POMJETTY'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent><groupId>org.apache.hbase.thirdparty</groupId><artifactId>hbase-thirdparty</artifactId><version>4.1.14</version></parent>
  <artifactId>hbase-shaded-jetty</artifactId>
  <dependencies>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-server</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-servlet</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-security</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-http</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-util</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-io</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-jmx</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-webapp</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-util-ajax</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-xml</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>javax.servlet</groupId><artifactId>javax.servlet-api</artifactId><version>4.0.1</version></dependency>
  </dependencies>
  <build><plugins><plugin>
    <groupId>org.apache.maven.plugins</groupId><artifactId>maven-shade-plugin</artifactId><version>3.6.2</version>
    <executions><execution><phase>package</phase><goals><goal>shade</goal></goals><configuration>
      <artifactSet>
        <includes><include>org.eclipse.jetty:*</include></includes>
        <excludes><exclude>javax.servlet:javax.servlet-api</exclude></excludes>
      </artifactSet>
      <relocations>
        <relocation><pattern>org.eclipse.jetty</pattern><shadedPattern>org.apache.hbase.thirdparty.org.eclipse.jetty</shadedPattern></relocation>
        <relocation><pattern>-org.eclipse.jetty</pattern><shadedPattern>-org.apache.hbase.thirdparty.org.eclipse.jetty</shadedPattern></relocation>
      </relocations>
      <transformers><transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/></transformers>
    </configuration></execution></executions>
  </plugin></plugins></build>
</project>
POMJETTY

cat > hbase-shaded-jersey/pom.xml <<'POMJERSEY'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent><groupId>org.apache.hbase.thirdparty</groupId><artifactId>hbase-thirdparty</artifactId><version>4.1.14</version></parent>
  <artifactId>hbase-shaded-jersey</artifactId>
  <dependencies>
    <dependency><groupId>org.glassfish.jersey.containers</groupId><artifactId>jersey-container-servlet-core</artifactId><version>2.46</version></dependency>
    <dependency><groupId>org.glassfish.jersey.core</groupId><artifactId>jersey-client</artifactId><version>2.46</version></dependency>
    <dependency><groupId>org.glassfish.jersey.core</groupId><artifactId>jersey-server</artifactId><version>2.46</version></dependency>
    <dependency><groupId>org.glassfish.jersey.media</groupId><artifactId>jersey-media-jaxb</artifactId><version>2.46</version></dependency>
    <dependency><groupId>org.glassfish.jersey.inject</groupId><artifactId>jersey-hk2</artifactId><version>2.46</version></dependency>
    <dependency><groupId>jakarta.ws.rs</groupId><artifactId>jakarta.ws.rs-api</artifactId><version>2.1.6</version></dependency>
    <dependency><groupId>jakarta.annotation</groupId><artifactId>jakarta.annotation-api</artifactId><version>1.3.5</version></dependency>
    <dependency><groupId>jakarta.validation</groupId><artifactId>jakarta.validation-api</artifactId><version>2.0.2</version></dependency>
    <dependency><groupId>org.glassfish.hk2.external</groupId><artifactId>jakarta.inject</artifactId><version>2.6.1</version></dependency>
    <dependency><groupId>org.javassist</groupId><artifactId>javassist</artifactId><version>3.30.2-GA</version></dependency>
  </dependencies>
  <build><plugins><plugin>
    <groupId>org.apache.maven.plugins</groupId><artifactId>maven-shade-plugin</artifactId><version>3.6.2</version>
    <executions><execution><phase>package</phase><goals><goal>shade</goal></goals><configuration>
      <artifactSet>
        <excludes>
          <exclude>jakarta.annotation:jakarta.annotation-api</exclude>
          <exclude>jakarta.validation:jakarta.validation-api</exclude>
          <exclude>org.glassfish.hk2.external:jakarta.inject</exclude>
          <exclude>org.javassist:javassist</exclude>
        </excludes>
      </artifactSet>
      <relocations>
        <relocation><pattern>javax.ws.rs</pattern><shadedPattern>org.apache.hbase.thirdparty.javax.ws.rs</shadedPattern></relocation>
        <relocation><pattern>org.glassfish</pattern><shadedPattern>org.apache.hbase.thirdparty.org.glassfish</shadedPattern></relocation>
        <relocation><pattern>jersey</pattern><shadedPattern>org.apache.hbase.thirdparty.jersey</shadedPattern></relocation>
        <relocation><pattern>com.sun.research</pattern><shadedPattern>org.apache.hbase.thirdparty.com.sun.research</shadedPattern></relocation>
        <relocation><pattern>org.aopalliance</pattern><shadedPattern>org.apache.hbase.thirdparty.org.aopalliance</shadedPattern></relocation>
        <relocation><pattern>org.jvnet.hk2</pattern><shadedPattern>org.apache.hbase.thirdparty.org.jvnet.hk2</shadedPattern></relocation>
      </relocations>
      <transformers><transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/></transformers>
    </configuration></execution></executions>
  </plugin></plugins></build>
</project>
POMJERSEY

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
jar tf hbase-shaded-thrift/target/hbase-shaded-thrift-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/org/apache/thrift/TBase.class'
jar tf hbase-shaded-thrift/target/hbase-shaded-thrift-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/org/apache/thrift/transport/THttpClient.class'
jar tf hbase-shaded-jetty/target/hbase-shaded-jetty-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/org/eclipse/jetty/server/Server.class'
jar tf hbase-shaded-jersey/target/hbase-shaded-jersey-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/org/glassfish/jersey/server/ResourceConfig.class'
jar tf hbase-shaded-jersey/target/hbase-shaded-jersey-%{version}.jar | grep -F 'org/apache/hbase/thirdparty/org/glassfish/hk2/api/Factory.class'
jar tf hbase-unsafe/target/hbase-unsafe-%{version}.jar | grep -F 'org/apache/hadoop/hbase/unsafe/HBaseUnsafeInternal.class'

%files -f .mfiles
%doc NOTICE.txt
%license LICENSE.txt

%changelog
%autochangelog
