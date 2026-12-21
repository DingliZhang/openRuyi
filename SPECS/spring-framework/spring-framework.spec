# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           spring-framework
Version:        7.1.1
Release:        %autorelease
Summary:        Spring Framework for developing enterprise Java applications
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/spring-projects/spring-framework
VCS:            git:https://github.com/spring-projects/spring-framework.git
#!RemoteAsset:  sha256:47f3393f982952122304e145b28e224c9fb70f76d701cc64fa94b4a349bbd77d
Source0:        https://codeload.github.com/spring-projects/spring-framework/tar.gz/refs/tags/v%{version}#/spring-framework-v%{version}.tar.gz
#!RemoteAsset:  sha256:51b693ab58a2bf90775c9829c8842edf7ac34dc76b465ae5fb16e133ab8cf42e
Source1:        https://maven.aliyun.com/repository/central/org/springframework/spring-framework-bom/%{version}/spring-framework-bom-%{version}.pom
#!RemoteAsset:  sha256:7e68840a07ba64cbb97c4ce9af2e4652b4c2f39428ea8eea544a8e05e38eca2d
Source2:        https://maven.aliyun.com/repository/central/org/springframework/spring-core/%{version}/spring-core-%{version}.pom
#!RemoteAsset:  sha256:974d07652a39c5aa036b91c6d5ff28919e68ecdf44215abd23e477cac5c9d6e9
Source3:        https://maven.aliyun.com/repository/central/org/springframework/spring-beans/%{version}/spring-beans-%{version}.pom
#!RemoteAsset:  sha256:68da6e682a1f3b2a5162253025f4a564f71c76d1b5d451ab3f1edffee8abc630
Source4:        https://maven.aliyun.com/repository/central/org/springframework/spring-expression/%{version}/spring-expression-%{version}.pom
#!RemoteAsset:  sha256:ea0a14f5edcc85bbb20e5caa54126cdde78d41fb328d75241a9233c46799ac82
Source5:        https://maven.aliyun.com/repository/central/org/springframework/spring-instrument/%{version}/spring-instrument-%{version}.pom
#!RemoteAsset:  sha256:faf7d046e80950c2e54efb8cd505a33dc0642c03c7d0d1a0385a25350537217f
Source6:        https://maven.aliyun.com/repository/central/org/springframework/spring-aop/%{version}/spring-aop-%{version}.pom
#!RemoteAsset:  sha256:0fb1c7119049fc3163f2a639bca1cc7685fba0ce1aee3c10c7e20a895629ce74
Source7:        https://maven.aliyun.com/repository/central/org/springframework/spring-context/%{version}/spring-context-%{version}.pom
#!RemoteAsset:  sha256:e08db68d6e222c6fba1e39c6266e03466573862748ec6801d4322f449fe26b65
Source8:        https://maven.aliyun.com/repository/central/org/springframework/spring-tx/%{version}/spring-tx-%{version}.pom
#!RemoteAsset:  sha256:adc99a03ae50248f1cd9ba52b3785544ed63bd4b2834538c29e9e19c3161fb9e
Source9:        https://maven.aliyun.com/repository/central/org/springframework/spring-jdbc/%{version}/spring-jdbc-%{version}.pom
#!RemoteAsset:  sha256:285f9b75886521a7831a257d643648884bb9bb72550da44408998343dd340120
Source10:       https://maven.aliyun.com/repository/central/org/springframework/spring-context-support/%{version}/spring-context-support-%{version}.pom
#!RemoteAsset:  sha256:300de140ca9cab55611fa791aaf6ed63bf914f5459e27e89435db6dfb91c7192
Source11:       https://maven.aliyun.com/repository/central/org/springframework/spring-r2dbc/%{version}/spring-r2dbc-%{version}.pom
#!RemoteAsset:  sha256:d220adbff081765e1b306a3c9f68247cebe09427c6edf0d0acd81a1ee578082d
Source12:       https://maven.aliyun.com/repository/central/org/springframework/spring-context-indexer/%{version}/spring-context-indexer-%{version}.pom
#!RemoteAsset:  sha256:a84931803f3668b439d58ed9d9c7ce82b6c61436d6b0e51d3ce25408d9851e43
Source13:       https://maven.aliyun.com/repository/central/org/springframework/spring-oxm/%{version}/spring-oxm-%{version}.pom
#!RemoteAsset:  sha256:6c5da9e615e7e831902e696f8d227dc806f6e24ae7d0573d3d1da82d85d7824d
Source14:       https://maven.aliyun.com/repository/central/org/springframework/spring-messaging/%{version}/spring-messaging-%{version}.pom
#!RemoteAsset:  sha256:82073569fc2027b6c397cd4804d514f8583562f899557662220b4a5b9d2627e2
Source15:       https://maven.aliyun.com/repository/central/org/springframework/spring-jms/%{version}/spring-jms-%{version}.pom
#!RemoteAsset:  sha256:15590c11882490dd11d1e906003d277a505f23cb5fd32867420781c875caa2fc
Source16:       https://maven.aliyun.com/repository/central/org/springframework/spring-web/%{version}/spring-web-%{version}.pom
#!RemoteAsset:  sha256:1113b00dfe95d9a1347d4ac7ac1b68b683ced2020392e51981111dfd9bd5059f
Source17:       https://maven.aliyun.com/repository/central/org/springframework/spring-webmvc/%{version}/spring-webmvc-%{version}.pom
#!RemoteAsset:  sha256:b454fb3f1723050e598d1422053c80ba050c9a02313afa99d86f5beb33678ee5
Source18:       https://maven.aliyun.com/repository/central/org/springframework/spring-websocket/%{version}/spring-websocket-%{version}.pom
#!RemoteAsset:  sha256:e5d6905513771bcf6eaa67692c51deda3f1d683f7be179738a15128b1f926d9c
Source19:       https://maven.aliyun.com/repository/central/org/springframework/spring-webflux/%{version}/spring-webflux-%{version}.pom
#!RemoteAsset:  sha256:8560f56991165b33abec6da95ef1adc2fb8770efef931264d5365a7b082cdf12
Source20:       https://maven.aliyun.com/repository/central/org/springframework/spring-orm/%{version}/spring-orm-%{version}.pom
#!RemoteAsset:  sha256:dba27b595780c4e6a27584b29ab7bedbcabc39f49e1a93049ecf09f92865be7e
Source21:       https://maven.aliyun.com/repository/central/org/springframework/spring-aspects/%{version}/spring-aspects-%{version}.pom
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
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.fasterxml:aalto-xml)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.librepdf:openpdf)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(com.h2database:h2)
BuildRequires:  mvn(com.palantir.javapoet:javapoet)
BuildRequires:  mvn(com.rometools:rome)
BuildRequires:  mvn(com.thoughtworks.xstream:xstream)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.micrometer:context-propagation)
BuildRequires:  mvn(io.micrometer:micrometer-jakarta9)
BuildRequires:  mvn(io.micrometer:micrometer-observation)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.projectreactor.netty:reactor-netty-core)
BuildRequires:  mvn(io.projectreactor.netty:reactor-netty-http)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(io.r2dbc:r2dbc-spi)
BuildRequires:  mvn(io.reactivex.rxjava3:rxjava)
BuildRequires:  mvn(io.rsocket:rsocket-core)
BuildRequires:  mvn(io.rsocket:rsocket-transport-netty)
BuildRequires:  mvn(io.smallrye.reactive:mutiny)
BuildRequires:  mvn(io.vavr:vavr)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.enterprise.concurrent:jakarta.enterprise.concurrent-api)
BuildRequires:  mvn(jakarta.faces:jakarta.faces-api)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api:3)
BuildRequires:  mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires:  mvn(jakarta.mail:jakarta.mail-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.resource:jakarta.resource-api:2)
BuildRequires:  mvn(jakarta.servlet.jsp.jstl:jakarta.servlet.jsp.jstl-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.websocket:jakarta.websocket-api)
BuildRequires:  mvn(jakarta.websocket:jakarta.websocket-client-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.money:money-api)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(io.github.beanshell:bsh)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.derby:derbyclient)
BuildRequires:  mvn(org.apache.derby:derbytools)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5-reactive)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.poi:poi)
BuildRequires:  mvn(org.apache.poi:poi-ooxml)
BuildRequires:  mvn(org.apache.tomcat.embed:tomcat-embed-core)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jsp-api)
BuildRequires:  mvn(org.apache.tomcat:tomcat-servlet-api)
BuildRequires:  mvn(org.apache.tomcat:tomcat-websocket)
BuildRequires:  mvn(org.aspectj:aspectjrt)
BuildRequires:  mvn(org.aspectj:aspectjtools)
BuildRequires:  mvn(org.aspectj:aspectjweaver)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.crac:crac)
BuildRequires:  mvn(org.eclipse.jetty.ee11.websocket:jetty-ee11-websocket-jetty-server)
BuildRequires:  mvn(org.eclipse.jetty.ee11:jetty-ee11-servlet)
BuildRequires:  mvn(org.eclipse.jetty.websocket:jetty-websocket-jetty-api)
BuildRequires:  mvn(org.eclipse.jetty.websocket:jetty-websocket-jetty-client)
BuildRequires:  mvn(org.eclipse.jetty.websocket:jetty-websocket-jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-reactive-httpclient)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util:12)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.core:5)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.jpa:5)
BuildRequires:  mvn(org.freemarker:freemarker)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.hibernate.orm:hibernate-core)
BuildRequires:  mvn(org.hibernate.validator:hibernate-validator:9) >= 9.2
BuildRequires:  mvn(org.hsqldb:hsqldb)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-reactive)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-reactor)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.quartz-scheduler:quartz)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.webjars:webjars-locator-lite)
BuildRequires:  mvn(org.yaml:snakeyaml)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-xml)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-yaml)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Spring Framework supplies dependency injection, expression evaluation,
aspect-oriented programming, application contexts, instrumentation and
transaction management. The database modules support JDBC and R2DBC.
The messaging libraries include JMS and RSocket integration. The XML
mapping module supports JAXB and XStream. Web applications can use
Spring MVC, WebFlux and WebSocket. The ORM module integrates Jakarta
Persistence with providers such as Hibernate and EclipseLink. Spring
Aspects provides AspectJ support for dependency injection, caching
and transactions.

%prep
%autosetup -p1
# BeanShell 3 consolidated the proxy implementation in bsh.This.
sed -i 's/\bXThis\b/This/g' \
    spring-context/src/main/java/org/springframework/scripting/bsh/BshScriptUtils.java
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
cp -p %{SOURCE13} spring-oxm/pom.xml
cp -p %{SOURCE14} spring-messaging/pom.xml
cp -p %{SOURCE15} spring-jms/pom.xml
cp -p %{SOURCE16} spring-web/pom.xml
cp -p %{SOURCE17} spring-webmvc/pom.xml
cp -p %{SOURCE18} spring-websocket/pom.xml
cp -p %{SOURCE19} spring-webflux/pom.xml
cp -p %{SOURCE20} spring-orm/pom.xml
cp -p %{SOURCE21} spring-aspects/pom.xml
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
    <module>spring-oxm</module>
    <module>spring-messaging</module>
    <module>spring-jms</module>
    <module>spring-web</module>
    <module>spring-webmvc</module>
    <module>spring-webflux</module>
    <module>spring-websocket</module>
    <module>spring-orm</module>
    <module>spring-aspects</module>
  </modules>
</project>
EOF
%mvn_package :spring-framework-reactor __noinstall
for module in spring-{core,beans,expression,instrument,aop,context,tx,jdbc,context-support,r2dbc,context-indexer,oxm,messaging,jms,web,webmvc,webflux,websocket,orm,aspects}; do
    mkdir -p "$module/src/main/resources/META-INF"
    cp -p LICENSE NOTICE "$module/src/main/resources/META-INF/"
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
        io.github.beanshell:bsh:any \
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

%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4 spring-oxm
%pom_xpath_set "pom:dependency[pom:artifactId='jakarta.xml.bind-api']/pom:scope" compile spring-oxm
for dep in com.thoughtworks.xstream:xstream:any \
        commons-logging:commons-logging:any \
        jakarta.activation:jakarta.activation-api:2 \
        org.jspecify:jspecify:any; do
    %pom_add_dep "$dep:provided" spring-oxm
done

for dep in com.fasterxml.jackson.core:jackson-databind:any \
        com.google.code.findbugs:jsr305:any \
        com.google.code.gson:gson:any \
        com.google.protobuf:protobuf-java-util:any \
        commons-logging:commons-logging:any \
        io.netty:netty-buffer:any \
        io.netty:netty-handler:any \
        io.netty:netty-transport:any \
        io.projectreactor.netty:reactor-netty-core:any \
        io.projectreactor.netty:reactor-netty-http:any \
        io.projectreactor:reactor-core:any \
        io.rsocket:rsocket-core:any \
        io.rsocket:rsocket-transport-netty:any \
        jakarta.json.bind:jakarta.json.bind-api:any \
        jakarta.validation:jakarta.validation-api:3 \
        jakarta.xml.bind:jakarta.xml.bind-api:4 \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.jetbrains.kotlinx:kotlinx-serialization-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-json-jvm:any \
        org.jspecify:jspecify:any \
        org.reactivestreams:reactive-streams:any \
        org.springframework:spring-context:%{version} \
        org.springframework:spring-oxm:%{version} \
        tools.jackson.core:jackson-databind:any; do
    %pom_add_dep "$dep:provided" spring-messaging
done

for dep in com.fasterxml.jackson.core:jackson-databind:any \
        commons-logging:commons-logging:any \
        io.micrometer:micrometer-jakarta9:any \
        jakarta.jms:jakarta.jms-api:3 \
        jakarta.resource:jakarta.resource-api:2 \
        jakarta.transaction:jakarta.transaction-api:2 \
        org.jspecify:jspecify:any \
        org.springframework:spring-aop:%{version} \
        org.springframework:spring-context:%{version} \
        org.springframework:spring-oxm:%{version} \
        tools.jackson.core:jackson-databind:any; do
    %pom_add_dep "$dep:provided" spring-jms
done

for dep in com.fasterxml.jackson.core:jackson-databind:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-cbor:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-smile:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-xml:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-yaml:any \
        com.fasterxml.woodstox:woodstox-core:any \
        com.fasterxml:aalto-xml:any \
        com.google.code.findbugs:jsr305:any \
        com.google.code.gson:gson:any \
        com.google.protobuf:protobuf-java-util:any \
        com.rometools:rome:any \
        commons-logging:commons-logging:any \
        io.micrometer:context-propagation:any \
        io.netty:netty-buffer:any \
        io.netty:netty-codec-http:any \
        io.netty:netty-handler:any \
        io.netty:netty-transport:any \
        io.projectreactor.netty:reactor-netty-http:any \
        io.projectreactor.tools:blockhound:any \
        io.projectreactor:reactor-core:any \
        io.reactivex.rxjava3:rxjava:any \
        jakarta.el:jakarta.el-api:any \
        jakarta.faces:jakarta.faces-api:any \
        jakarta.json.bind:jakarta.json.bind-api:any \
        jakarta.validation:jakarta.validation-api:3 \
        jakarta.xml.bind:jakarta.xml.bind-api:4 \
        org.apache.httpcomponents.client5:httpclient5:any \
        org.apache.httpcomponents.core5:httpcore5-reactive:any \
        org.apache.httpcomponents.core5:httpcore5:any \
        org.apache.tomcat.embed:tomcat-embed-core:any \
        org.apache.tomcat:tomcat-jsp-api:any \
        org.apache.tomcat:tomcat-servlet-api:any \
        org.codehaus.groovy:groovy-all:any \
        org.eclipse.jetty.ee11:jetty-ee11-servlet:any \
        org.eclipse.jetty:jetty-client:12 \
        org.eclipse.jetty:jetty-http:12 \
        org.eclipse.jetty:jetty-io:12 \
        org.eclipse.jetty:jetty-reactive-httpclient:any \
        org.eclipse.jetty:jetty-server:12 \
        org.eclipse.jetty:jetty-util:12 \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-json-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm:any \
        org.jspecify:jspecify:any \
        org.reactivestreams:reactive-streams:any \
        org.springframework:spring-aop:%{version} \
        org.springframework:spring-context:%{version} \
        org.springframework:spring-oxm:%{version} \
        tools.jackson.core:jackson-databind:any \
        tools.jackson.dataformat:jackson-dataformat-cbor:any \
        tools.jackson.dataformat:jackson-dataformat-smile:any \
        tools.jackson.dataformat:jackson-dataformat-xml:any \
        tools.jackson.dataformat:jackson-dataformat-yaml:any; do
    %pom_add_dep "$dep:provided" spring-web
done

for dep in com.fasterxml.jackson.core:jackson-databind:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-cbor:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-smile:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-xml:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-yaml:any \
        com.github.librepdf:openpdf:any \
        com.google.code.findbugs:jsr305:any \
        com.rometools:rome:any \
        commons-logging:commons-logging:any \
        io.micrometer:context-propagation:any \
        jakarta.el:jakarta.el-api:any \
        jakarta.servlet.jsp.jstl:jakarta.servlet.jsp.jstl-api:any \
        jakarta.validation:jakarta.validation-api:3 \
        jakarta.xml.bind:jakarta.xml.bind-api:4 \
        org.apache.poi:poi-ooxml:any \
        org.apache.poi:poi:any \
        org.apache.tomcat:tomcat-jsp-api:any \
        org.apache.tomcat:tomcat-servlet-api:any \
        org.codehaus.groovy:groovy-all:any \
        org.freemarker:freemarker:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-json-jvm:any \
        org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm:any \
        org.jspecify:jspecify:any \
        org.reactivestreams:reactive-streams:any \
        org.springframework:spring-context-support:%{version} \
        org.springframework:spring-oxm:%{version} \
        org.webjars:webjars-locator-lite:any \
        tools.jackson.core:jackson-databind:any \
        tools.jackson.dataformat:jackson-dataformat-cbor:any \
        tools.jackson.dataformat:jackson-dataformat-smile:any \
        tools.jackson.dataformat:jackson-dataformat-xml:any \
        tools.jackson.dataformat:jackson-dataformat-yaml:any; do
    %pom_add_dep "$dep:provided" spring-webmvc
done

for dep in com.fasterxml.jackson.core:jackson-databind:any \
        com.fasterxml.jackson.dataformat:jackson-dataformat-smile:any \
        com.google.code.findbugs:jsr305:any \
        com.google.protobuf:protobuf-java-util:any \
        commons-logging:commons-logging:any \
        io.micrometer:context-propagation:any \
        io.projectreactor.netty:reactor-netty-http:any \
        jakarta.validation:jakarta.validation-api:3 \
        jakarta.websocket:jakarta.websocket-api:any \
        jakarta.websocket:jakarta.websocket-client-api:any \
        org.apache.tomcat:tomcat-servlet-api:any \
        org.apache.tomcat:tomcat-websocket:any \
        org.eclipse.jetty.ee11.websocket:jetty-ee11-websocket-jetty-server:any \
        org.eclipse.jetty.websocket:jetty-websocket-jetty-client:any \
        org.eclipse.jetty.websocket:jetty-websocket-jetty-server:any \
        org.eclipse.jetty:jetty-http:12 \
        org.eclipse.jetty:jetty-io:12 \
        org.eclipse.jetty:jetty-server:12 \
        org.eclipse.jetty:jetty-util:12 \
        org.freemarker:freemarker:any \
        org.jetbrains.kotlin:kotlin-reflect:any \
        org.jetbrains.kotlin:kotlin-stdlib:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactive:any \
        org.jetbrains.kotlinx:kotlinx-coroutines-reactor:any \
        org.jspecify:jspecify:any \
        org.reactivestreams:reactive-streams:any \
        org.springframework:spring-context-support:%{version} \
        org.springframework:spring-context:%{version} \
        org.webjars:webjars-locator-lite:any \
        tools.jackson.core:jackson-databind:any \
        tools.jackson.dataformat:jackson-dataformat-smile:any; do
    %pom_add_dep "$dep:provided" spring-webflux
done

for dep in com.fasterxml.jackson.core:jackson-databind:any \
        commons-logging:commons-logging:any \
        jakarta.websocket:jakarta.websocket-api:any \
        jakarta.websocket:jakarta.websocket-client-api:any \
        org.apache.tomcat:tomcat-servlet-api:any \
        org.eclipse.jetty.ee11.websocket:jetty-ee11-websocket-jetty-server:any \
        org.eclipse.jetty.websocket:jetty-websocket-jetty-api:any \
        org.eclipse.jetty:jetty-client:12 \
        org.eclipse.jetty:jetty-io:12 \
        org.eclipse.jetty:jetty-server:12 \
        org.eclipse.jetty:jetty-util:12 \
        org.jspecify:jspecify:any \
        org.springframework:spring-messaging:%{version} \
        org.springframework:spring-webmvc:%{version} \
        tools.jackson.core:jackson-databind:any; do
    %pom_add_dep "$dep:provided" spring-websocket
done

for dep in commons-logging:commons-logging:any \
        jakarta.persistence:jakarta.persistence-api:3 \
        jakarta.transaction:jakarta.transaction-api:2 \
        org.apache.tomcat:tomcat-servlet-api:any \
        org.eclipse.persistence:org.eclipse.persistence.core:5 \
        org.eclipse.persistence:org.eclipse.persistence.jpa:5 \
        org.graalvm.sdk:nativeimage:any \
        org.hibernate.orm:hibernate-core:any \
        org.jspecify:jspecify:any \
        org.springframework:spring-aop:%{version} \
        org.springframework:spring-context:%{version} \
        org.springframework:spring-web:%{version}; do
    %pom_add_dep "$dep:provided" spring-orm
done

for dep in commons-logging:commons-logging:any \
        jakarta.transaction:jakarta.transaction-api:2 \
        javax.cache:cache-api:any \
        org.aspectj:aspectjrt:any \
        org.jspecify:jspecify:any \
        org.springframework:spring-aop:%{version} \
        org.springframework:spring-beans:%{version} \
        org.springframework:spring-context-support:%{version} \
        org.springframework:spring-context:%{version} \
        org.springframework:spring-orm:%{version} \
        org.springframework:spring-tx:%{version}; do
    %pom_add_dep "$dep:provided" spring-aspects
done

# Compile Java and AspectJ sources together, as in spring-aspects.gradle.
%pom_add_plugin :maven-compiler-plugin spring-aspects '
    <executions>
        <execution>
            <id>default-compile</id>
            <phase>none</phase>
        </execution>
    </executions>'
%pom_add_plugin :maven-antrun-plugin spring-aspects '
    <executions>
        <execution>
            <phase>compile</phase>
            <goals><goal>run</goal></goals>
            <configuration>
                <target>
                    <property name="classpath" refid="maven.compile.classpath"/>
                    <exec executable="ajc" failonerror="true">
                        <arg value="-17"/>
                        <arg value="-parameters"/>
                        <arg value="-proc:none"/>
                        <arg value="-classpath"/>
                        <arg value="${classpath}"/>
                        <arg value="-sourceroots"/>
                        <arg value="${project.basedir}/src/main/java"/>
                        <arg value="-d"/>
                        <arg value="${project.build.outputDirectory}"/>
                    </exec>
                </target>
            </configuration>
        </execution>
    </executions>'

# Compile the Kotlin extensions after the Java API in each module.
for module in spring-{core,beans,context,tx,jdbc,r2dbc,messaging,web,webmvc,webflux}; do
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
%license LICENSE NOTICE
%{_javadir}/%{name}/spring-jcl.jar

%changelog
%autochangelog
