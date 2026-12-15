# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-allocation-instrumenter
Version:        3.3.6
Release:        %autorelease
Summary:        Java agent for recording memory allocations
License:        Apache-2.0
URL:            https://github.com/google/allocation-instrumenter
VCS:            git:https://github.com/google/allocation-instrumenter.git
#!RemoteAsset:  sha256:9ea39a9a5e073fdca49708137dfa5952340f351f9b1f176e64ce7726bc9686a1
Source0:        https://codeload.github.com/google/allocation-instrumenter/tar.gz/refs/tags/%{name}-%{version}#/allocation-instrumenter-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:58b355ae575a2741645664742f08362839673aee010a7f887adf6048ef153444
Source1:        https://maven.aliyun.com/repository/central/com/google/code/java-allocation-instrumenter/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -i
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.bcel:bcel)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

# JVM agents cannot assume the application provides compatible libraries.
Provides:       bundled(guava)
Provides:       bundled(objectweb-asm)

%description
This Java agent instruments allocation sites and reports the allocated
objects to application-defined samplers. It can also attach callbacks
to constructors for selected classes.

%prep
%autosetup -n allocation-instrumenter-%{name}-%{version}
find . -name '*.jar' -delete
mkdir agent tests
mv src agent/
cp -p %{SOURCE1} agent/pom.xml
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.code.java-allocation-instrumenter</groupId>
  <artifactId>instrumenter-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules><module>agent</module><module>tests</module></modules>
</project>
POM
cat > tests/pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.code.java-allocation-instrumenter</groupId>
  <artifactId>instrumenter-tests</artifactId>
  <version>%{version}</version>
</project>
POM

# Expand the bootstrap class template using the substitutions in builddefs.bzl.
pkg=com/google/monitoring/runtime/instrumentation
main=agent/src/main/java/$pkg
unit=agent/src/test/java/$pkg
sed -e 's/CLASS_NAME/AllocationInstrumenter/g' \
    -e 's/PACKAGE/com.google.monitoring.runtime.instrumentation/g' \
    -e "s|PATH_TO_CLASS|$pkg/AllocationInstrumenterBootstrap.class|g" \
    -e 's/PREMAIN_CLASS/com.google.monitoring.runtime.instrumentation.AllocationInstrumenter/g' \
    -e 's|GENERATOR|allocation_instrumenter/builddefs.bzl|g' \
    "$main/Bootstrap.java.in" > "$main/AllocationInstrumenterBootstrap.java"
bash "$unit/build_big_java.sh" "$unit/MuchTooBig.java"
mkdir -p tests/src/test/java/$pkg
mv "$unit"/{InstrumenterRef,ConstructorInstrumenter,MetaspaceExhaustion}Test.java tests/src/test/java/$pkg/

%pom_add_dep org.ow2.asm:asm agent
%pom_add_dep org.ow2.asm:asm-commons agent
%pom_add_dep com.google.guava:guava agent
%pom_add_dep com.google.guava:failureaccess agent
%pom_add_dep org.apache.bcel:bcel:any:test agent
%pom_add_dep com.google.guava:guava-testlib:any:test tests
%pom_add_dep com.google.code.java-allocation-instrumenter:%{name}:%{version}:test tests
%pom_add_dep junit:junit:any:test agent
%pom_add_dep junit:junit:any:test tests

# Reproduce the agent manifest and the private packages in rules.txt.
%pom_add_plugin :maven-shade-plugin agent '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <minimizeJar>true</minimizeJar>
        <artifactSet>
          <includes>
            <include>org.ow2.asm:*</include>
            <include>com.google.guava:*</include>
          </includes>
        </artifactSet>
        <filters>
          <filter>
            <artifact>*:*</artifact>
            <excludes>
              <exclude>module-info.class</exclude>
              <exclude>META-INF/versions/*/module-info.class</exclude>
            </excludes>
          </filter>
        </filters>
        <relocations>
          <relocation>
            <pattern>org.objectweb.asm</pattern>
            <shadedPattern>com.google.monitoring.runtime.instrumentation.asm</shadedPattern>
          </relocation>
          <relocation>
            <pattern>com.google.common</pattern>
            <shadedPattern>com.google.monitoring.runtime.instrumentation.common.com.google.common</shadedPattern>
          </relocation>
        </relocations>
        <transformers>
          <transformer implementation="org.apache.maven.plugins.shade.resource.ManifestResourceTransformer">
            <manifestEntries>
              <Premain-Class>com.google.monitoring.runtime.instrumentation.AllocationInstrumenterBootstrap</Premain-Class>
              <Can-Redefine-Classes>true</Can-Redefine-Classes>
              <Can-Retransform-Classes>true</Can-Retransform-Classes>
            </manifestEntries>
          </transformer>
        </transformers>
      </configuration>
    </execution>
  </executions>'

# These three JUnit targets need the packaged agent in separate JVMs.
provider='<dependencies>
  <dependency>
    <groupId>org.apache.maven.surefire</groupId>
    <artifactId>surefire-junit4</artifactId>
    <version>SYSTEM</version>
  </dependency>
</dependencies>'
%pom_add_plugin -- :maven-surefire-plugin agent "$provider<configuration><argLine>-Xms1024m -Xmx1024m</argLine></configuration>"
agent=-javaagent:../agent/target/%{name}-%{version}.jar
%pom_add_plugin -- :maven-surefire-plugin tests "$provider
  <executions>
    <execution>
      <id>default-test</id>
      <configuration>
        <includes><include>**/InstrumenterRefTest.java</include></includes>
        <argLine>-Xverify:remote $agent</argLine>
      </configuration>
    </execution>
    <execution>
      <id>constructors</id>
      <goals><goal>test</goal></goals>
      <configuration>
        <includes><include>**/ConstructorInstrumenterTest.java</include></includes>
        <argLine>-Xverify:remote $agent=manualOnly,subclassesAlso</argLine>
      </configuration>
    </execution>
    <execution>
      <id>metaspace</id>
      <goals><goal>test</goal></goals>
      <configuration>
        <includes><include>**/MetaspaceExhaustionTest.java</include></includes>
        <argLine>-XX:MaxMetaspaceSize=32m $agent=manualOnly,subclassesAlso</argLine>
      </configuration>
    </execution>
  </executions>"

# Publish the upstream agent POM. The build-only Guava and ASM dependencies
# have been relocated into the agent by the shade execution.
%build -a
%mvn_artifact %{SOURCE1} agent/target/%{name}-%{version}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
