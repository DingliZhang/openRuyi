# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           spring-framework
Version:        7.1.0
Release:        %autorelease
Summary:        Spring Framework core, context and database integration
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/spring-projects/spring-framework
VCS:            git:https://github.com/spring-projects/spring-framework.git
#!RemoteAsset:  sha256:ab0e867a5aefecb80bf7f543b1e3f26dc919c12aa6d635fd1425d0e02e2d0880
Source0:        https://codeload.github.com/spring-projects/spring-framework/tar.gz/refs/tags/v%{version}#/spring-framework-v%{version}.tar.gz
#!RemoteAsset:  sha256:8f2a2c585e72bf2c8ed4c6609c3e4022f5e88428345e3ba71abc0819db4256db
Source1:        https://maven.aliyun.com/repository/central/org/springframework/spring-framework-bom/%{version}/spring-framework-bom-%{version}.pom
#!RemoteAsset:  sha256:fe709672bdbeea85d0a92330c6868cf547612329ea72a49ca3d684a6d7bd5a39
Source2:        https://maven.aliyun.com/repository/central/org/springframework/spring-core/%{version}/spring-core-%{version}.pom
#!RemoteAsset:  sha256:f32fb5f9263b0528a42db2be16baa3b90a029f5228ed6908be89bfd192cdda00
Source3:        https://maven.aliyun.com/repository/central/org/springframework/spring-beans/%{version}/spring-beans-%{version}.pom
#!RemoteAsset:  sha256:9e3a70db59876f4a9ecbab2ad0d0e9134f8d5c6142bef3cbdd230297cb0fa6b4
Source4:        https://maven.aliyun.com/repository/central/org/springframework/spring-expression/%{version}/spring-expression-%{version}.pom
#!RemoteAsset:  sha256:1da598bd0a6d11ccf28d1b12d9048da4aa9120b9d57712a5b3c8c4ce227c188e
Source5:        https://maven.aliyun.com/repository/central/org/springframework/spring-instrument/%{version}/spring-instrument-%{version}.pom
#!RemoteAsset:  sha256:5d080736fe72afae8e18235497b0d9e677faa9b861ce078c5733ba392e004fe9
Source6:        https://maven.aliyun.com/repository/central/org/springframework/spring-aop/%{version}/spring-aop-%{version}.pom
#!RemoteAsset:  sha256:9c15dd7c333758953af93c08e64e12737ad64981d95e8859c36f4f782859c122
Source7:        https://maven.aliyun.com/repository/central/org/springframework/spring-context/%{version}/spring-context-%{version}.pom
#!RemoteAsset:  sha256:0da6fcaa13446a654d2f019a63c086f3910d8aab7c386199205e4c6ce41f70f7
Source8:        https://maven.aliyun.com/repository/central/org/springframework/spring-tx/%{version}/spring-tx-%{version}.pom
#!RemoteAsset:  sha256:e5942329bc1b838fcf92541d247c02184ae138823aacde73e1fd85d7885ded00
Source9:        https://maven.aliyun.com/repository/central/org/springframework/spring-jdbc/%{version}/spring-jdbc-%{version}.pom
#!RemoteAsset:  sha256:53ae9390a3b6985efd18d401ca3f3cac5b00c110dee36f3442a286286864ea86
Source10:       https://maven.aliyun.com/repository/central/org/springframework/spring-context-support/%{version}/spring-context-support-%{version}.pom
#!RemoteAsset:  sha256:c50a9f8226bc232cceada35182df9dd659f98e117e556e5afca00748ef68dec7
Source11:       https://maven.aliyun.com/repository/central/org/springframework/spring-r2dbc/%{version}/spring-r2dbc-%{version}.pom
#!RemoteAsset:  sha256:8897c742a4a0eacc2f36b30d9921dad849db01c9df844b4943f98d07d25850de
Source12:       https://maven.aliyun.com/repository/central/org/springframework/spring-context-indexer/%{version}/spring-context-indexer-%{version}.pom
%if %{with bootstrap}
# This compiler is a build tool only. Use the packaged Kotlin libraries.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source50:       https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
Source51:       spring-kotlin.sh
BuildArch:      noarch
BuildSystem:    maven

# Keep the legacy publisher bridge, async cache and scripting adapters.
Patch2001:      2001-support-distribution-adapters.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dmaven.compiler.parameters=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.h2database:h2)
BuildRequires:  mvn(com.palantir.javapoet:javapoet)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.micrometer:context-propagation)
BuildRequires:  mvn(io.micrometer:micrometer-observation)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(io.r2dbc:r2dbc-spi)
BuildRequires:  mvn(io.reactivex.rxjava3:rxjava)
BuildRequires:  mvn(io.smallrye.reactive:mutiny)
BuildRequires:  mvn(io.vavr:vavr)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires:  mvn(jakarta.enterprise.concurrent:jakarta.enterprise.concurrent-api)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(jakarta.mail:jakarta.mail-api)
BuildRequires:  mvn(jakarta.resource:jakarta.resource-api:2)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.money:money-api)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.apache-extras.beanshell:bsh)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.derby:derbyclient)
BuildRequires:  mvn(org.apache.derby:derbytools)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.aspectj:aspectjweaver)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.crac:crac)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util:12)
BuildRequires:  mvn(org.freemarker:freemarker)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.hibernate.validator:hibernate-validator:9)
BuildRequires:  mvn(org.hsqldb:hsqldb)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-reactive)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-reactor)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.quartz-scheduler:quartz)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.yaml:snakeyaml)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Spring Framework supplies dependency injection, expression evaluation,
aspect-oriented programming, application contexts, instrumentation and
transaction management. The database modules support JDBC and R2DBC.

%prep
%autosetup -p1
sed -i 's/${version}/%{version}/g;s/${copyright}/2026/g' framework-docs/src/docs/dist/notice.txt
%if %{with bootstrap}
unzip -q %{SOURCE50} 'kotlinc/lib/*'
%endif
cp -p %{SOURCE51} spring-kotlin.sh

# Use the published module metadata with the distribution Maven build.
mkdir spring-framework-bom
cp -p %{SOURCE1} spring-framework-bom/pom.xml
cp -p %{SOURCE2} spring-core/pom.xml
cp -p %{SOURCE3} spring-beans/pom.xml
cp -p %{SOURCE4} spring-expression/pom.xml
cp -p %{SOURCE5} spring-instrument/pom.xml
cp -p %{SOURCE6} spring-aop/pom.xml
cp -p %{SOURCE7} spring-context/pom.xml
cp -p %{SOURCE8} spring-tx/pom.xml
cp -p %{SOURCE9} spring-jdbc/pom.xml
cp -p %{SOURCE10} spring-context-support/pom.xml
cp -p %{SOURCE11} spring-r2dbc/pom.xml
cp -p %{SOURCE12} spring-context-indexer/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.springframework</groupId>
  <artifactId>spring-framework-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>spring-framework-bom</module>
    <module>spring-core</module>
    <module>spring-beans</module>
    <module>spring-expression</module>
    <module>spring-instrument</module>
    <module>spring-aop</module>
    <module>spring-context</module>
    <module>spring-tx</module>
    <module>spring-jdbc</module>
    <module>spring-context-support</module>
    <module>spring-r2dbc</module>
    <module>spring-context-indexer</module>
  </modules>
</project>
EOF
%mvn_package :spring-framework-reactor __noinstall
for module in spring-{core,beans,expression,instrument,aop,context,tx,jdbc,context-support,r2dbc,context-indexer}; do
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin "$module" "
        <configuration>
            <archive>
                <manifestEntries>
                    <Automatic-Module-Name>${module//-/.}</Automatic-Module-Name>
                    <Implementation-Title>$module</Implementation-Title>
                    <Implementation-Version>%{version}</Implementation-Version>
                </manifestEntries>
            </archive>
        </configuration>"
done

%pom_xpath_inject pom:manifestEntries '
    <Premain-Class>org.springframework.instrument.InstrumentationSavingAgent</Premain-Class>
    <Agent-Class>org.springframework.instrument.InstrumentationSavingAgent</Agent-Class>
    <Can-Redefine-Classes>true</Can-Redefine-Classes>
    <Can-Retransform-Classes>true</Can-Retransform-Classes>
    <Can-Set-Native-Method-Prefix>false</Can-Set-Native-Method-Prefix>' spring-instrument

%pom_add_dep org.springframework:spring-context:%{version}:provided spring-tx spring-jdbc
%pom_add_dep org.springframework:spring-aop:%{version}:provided spring-tx

%pom_add_dep org.springframework:spring-instrument:%{version}:provided spring-context
%pom_add_dep org.springframework:spring-jdbc:%{version}:provided spring-context-support
%pom_add_dep org.springframework:spring-tx:%{version}:provided spring-context-support

# The upstream Gradle build compiles optional adapters against these APIs.
for dep in com.google.code.findbugs:jsr305:any \
        io.micrometer:context-propagation:any \
        io.netty:netty-buffer:any \
        io.netty:netty-common:any \
        io.projectreactor.tools:blockhound:any \
        io.projectreactor:reactor-core:any \
        io.reactivex.rxjava3:rxjava:any \
        io.smallrye.reactive:mutiny:any \
        net.sf.jopt-simple:jopt-simple:any \
        org.apache.ant:ant:any \
        org.aspectj:aspectjweaver:any \
        org.eclipse.jetty:jetty-io:12 \
        org.eclipse.jetty:jetty-util:12 \
        org.graalvm.sdk:nativeimage:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.reactivestreams:reactive-streams:any; do
    %pom_add_dep "$dep:provided" spring-core
done
for dep in jakarta.inject:jakarta.inject-api:any \
        org.codehaus.groovy:groovy-all:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.reactivestreams:reactive-streams:any \
        org.yaml:snakeyaml:any; do
    %pom_add_dep "$dep:provided" spring-beans
done
for dep in org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any; do
    %pom_add_dep "$dep:provided" spring-expression
done
for dep in com.google.code.findbugs:jsr305:any \
        io.projectreactor:reactor-core:any \
        org.apache.commons:commons-pool2:any \
        org.aspectj:aspectjweaver:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.reactivestreams:reactive-streams:any; do
    %pom_add_dep "$dep:provided" spring-aop
done
for dep in com.google.code.findbugs:jsr305:any \
        io.micrometer:context-propagation:any \
        io.projectreactor:reactor-core:any \
        jakarta.annotation:jakarta.annotation-api:3 \
        jakarta.ejb:jakarta.ejb-api:any \
        jakarta.enterprise.concurrent:jakarta.enterprise.concurrent-api:any \
        jakarta.inject:jakarta.inject-api:any \
        jakarta.interceptor:jakarta.interceptor-api:any \
        jakarta.validation:jakarta.validation-api:3 \
        javax.money:money-api:any \
        org.apache-extras.beanshell:bsh:any \
        org.aspectj:aspectjweaver:any \
        org.codehaus.groovy:groovy-all:any \
        org.crac:crac:any \
        org.hibernate.validator:hibernate-validator:9 \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.reactivestreams:reactive-streams:any; do
    %pom_add_dep "$dep:provided" spring-context
done
for dep in io.projectreactor:reactor-core:any \
        io.vavr:vavr:any \
        jakarta.ejb:jakarta.ejb-api:any \
        jakarta.interceptor:jakarta.interceptor-api:any \
        jakarta.resource:jakarta.resource-api:2 \
        jakarta.transaction:jakarta.transaction-api:2 \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.reactivestreams:reactive-streams:any; do
    %pom_add_dep "$dep:provided" spring-tx
done
for dep in com.h2database:h2:any \
        jakarta.transaction:jakarta.transaction-api:2 \
        org.apache.derby:derby:any \
        org.apache.derby:derbyclient:any \
        org.apache.derby:derbytools:any \
        org.hsqldb:hsqldb:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any; do
    %pom_add_dep "$dep:provided" spring-jdbc
done
for dep in com.github.ben-manes.caffeine:caffeine:any \
        jakarta.activation:jakarta.activation-api:2 \
        jakarta.mail:jakarta.mail-api:any \
        javax.cache:cache-api:any \
        org.freemarker:freemarker:any \
        org.quartz-scheduler:quartz:any; do
    %pom_add_dep "$dep:provided" spring-context-support
done
for dep in com.google.code.findbugs:jsr305:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.reactivestreams:reactive-streams:any; do
    %pom_add_dep "$dep:provided" spring-r2dbc
done

# Compile the Kotlin extensions after the Java API in each module.
for module in spring-{core,beans,context,tx,jdbc,r2dbc}; do
    %pom_add_plugin :maven-antrun-plugin "$module" '
        <executions>
            <execution>
                <phase>process-classes</phase>
                <goals><goal>run</goal></goals>
                <configuration>
                    <target>
                        <property name="classpath" refid="maven.compile.classpath"/>
                        <exec executable="bash" failonerror="true" dir="${project.basedir}">
                            <arg value="../spring-kotlin.sh"/>
                            <arg value="${project.artifactId}"/>
                            <arg value="${classpath}"/>
                        </exec>
                    </target>
                </configuration>
            </execution>
        </executions>'
done

# Use the upstream virtual-thread and class-file implementations on newer VMs.
%pom_xpath_inject pom:manifestEntries '<Multi-Release>true</Multi-Release>' spring-core
%pom_add_plugin :maven-compiler-plugin spring-core '
    <executions>
        <execution>
            <id>java21</id>
            <goals><goal>compile</goal></goals>
            <configuration>
                <release>21</release>
                <multiReleaseOutput>true</multiReleaseOutput>
                <compileSourceRoots>
                    <compileSourceRoot>${project.basedir}/src/main/java21</compileSourceRoot>
                </compileSourceRoots>
            </configuration>
        </execution>
        <execution>
            <id>java24</id>
            <goals><goal>compile</goal></goals>
            <configuration>
                <release>24</release>
                <multiReleaseOutput>true</multiReleaseOutput>
                <compileSourceRoots>
                    <compileSourceRoot>${project.basedir}/src/main/java24</compileSourceRoot>
                </compileSourceRoots>
            </configuration>
        </execution>
    </executions>'

# Reproduce the JavaPoet and Objenesis relocations from spring-core.gradle.
mkdir repack
cat > repack/pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.springframework</groupId>
  <artifactId>spring-repack</artifactId>
  <version>%{version}</version>
</project>
EOF
%pom_add_dep com.palantir.javapoet:javapoet repack
%pom_add_dep org.objenesis:objenesis repack
%pom_add_plugin org.apache.maven.plugins:maven-shade-plugin repack '
    <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <artifactSet>
            <includes>
                <include>com.palantir.javapoet:javapoet</include>
                <include>org.objenesis:objenesis</include>
            </includes>
        </artifactSet>
        <relocations>
            <relocation>
                <pattern>com.palantir.javapoet</pattern>
                <shadedPattern>org.springframework.javapoet</shadedPattern>
            </relocation>
            <relocation>
                <pattern>org.objenesis</pattern>
                <shadedPattern>org.springframework.objenesis</shadedPattern>
            </relocation>
        </relocations>
    </configuration>
    <executions>
        <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
        </execution>
    </executions>'

%build -p
xmvn --offline --batch-mode -f repack/pom.xml -Dmaven.test.skip=true package
# Include the relocated classes alongside the Spring adapter sources.
(
    cd spring-core/src/main/resources
    jar xf ../../../../repack/target/spring-repack-%{version}.jar org/springframework
)

%install -a
# The shipped Hive launcher links to the old Spring JCL path. Spring 7 uses
# Apache Commons Logging directly. Preserve that path without a Maven alias.
ln -s ../apache-commons-logging/commons-logging.jar \
    %{buildroot}%{_javadir}/%{name}/spring-jcl.jar

%files -f .mfiles
%doc README.md
%license framework-docs/src/docs/dist/license.txt framework-docs/src/docs/dist/notice.txt
%{_javadir}/%{name}/spring-jcl.jar

%changelog
%autochangelog
