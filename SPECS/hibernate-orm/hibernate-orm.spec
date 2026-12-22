# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag 7.4.18

Name:           hibernate-orm
Version:        %{tag}.Final
Release:        %autorelease
Summary:        Hibernate object-relational mapping and Jakarta Persistence provider
License:        Apache-2.0
URL:            https://hibernate.org/orm/
VCS:            git:https://github.com/hibernate/hibernate-orm.git
#!RemoteAsset:  sha256:4cf724739b6a60871e9d75e5732e1bee4cb1b9b7680534073cfdaa270e746796
Source0:        https://codeload.github.com/hibernate/hibernate-orm/tar.gz/refs/tags/%{tag}#/hibernate-orm-%{tag}.tar.gz
#!RemoteAsset:  sha256:20c06a06703e64b6ef59ea005be5d62d43722624ae908692e501ced359d6564c
Source1:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-platform/%{version}/hibernate-platform-%{version}.pom
#!RemoteAsset:  sha256:cf34e60da8636d6b2b5ba3fd9cb012471fea8b11371b5602145b6d3dcb016df0
Source2:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-core/%{version}/hibernate-core-%{version}.pom
#!RemoteAsset:  sha256:7f750250d3cefb76956cf227736c21aa36f444924a36076f1372ea3100691626
Source3:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-processor/%{version}/hibernate-processor-%{version}.pom
#!RemoteAsset:  sha256:063c6861ccb55c0a87372827099bbe1ff0722df7e2496afaf8054567caadac9f
Source4:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-community-dialects/%{version}/hibernate-community-dialects-%{version}.pom
#!RemoteAsset:  sha256:dd27a352d21dcf8c4d21e698da15bcc48d3a17fa527c05eab0a5696fa1bf0c80
Source5:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-envers/%{version}/hibernate-envers-%{version}.pom
#!RemoteAsset:  sha256:d19b59acca0ca4a89c00a18e57fa3d60966564fdaf2afc949696d028969ac323
Source6:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-scan-jandex/%{version}/hibernate-scan-jandex-%{version}.pom
#!RemoteAsset:  sha256:bd7683bae31f9b774f26f5b92bc96ef33e12a10db3d5cf51bdb71e55b8058312
Source7:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-c3p0/%{version}/hibernate-c3p0-%{version}.pom
#!RemoteAsset:  sha256:4d26ca82bf8136993b21b2e755a015b08893bb8d313b4e9984e298713a51be25
Source8:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-hikaricp/%{version}/hibernate-hikaricp-%{version}.pom
#!RemoteAsset:  sha256:871bec9880fa67f3572ef783d2b65e3fcc5841d16b0b7a45f7f2a07cd12c1b08
Source9:        https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-jcache/%{version}/hibernate-jcache-%{version}.pom
#!RemoteAsset:  sha256:e4e9ed3af4ee88cdf8360a0173647e5f330d4118ca694612327a6a1c04ecb728
Source10:       https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-jfr/%{version}/hibernate-jfr-%{version}.pom
#!RemoteAsset:  sha256:c2906f9213b47972a1b11de0a6624e5413414906f1f422f37d82a85bd16ec2b7
Source11:       https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-micrometer/%{version}/hibernate-micrometer-%{version}.pom
#!RemoteAsset:  sha256:566eb40604ddb4efb87ef5aeb189da863d33827d2d1b79daa990b1825f4350bc
Source12:       https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-vector/%{version}/hibernate-vector-%{version}.pom
#!RemoteAsset:  sha256:40837e44677f5b8c0820b2c8b1581bd4b451bcec5f56b4a6e22dfc246e414c9b
Source13:       https://maven.aliyun.com/repository/central/org/hibernate/orm/hibernate-graalvm/%{version}/hibernate-graalvm-%{version}.pom
# Load the Oracle JDBC and OSON integrations at runtime.
Patch2001:      2001-load-optional-oracle-jdbc-extensions.patch
# Detect Oracle sparse vector support at runtime.
Patch2002:      2002-load-optional-oracle-vector-api.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dmaven.compiler.parameters=true

BuildRequires:  antlr4
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(com.mchange:c3p0)
BuildRequires:  mvn(com.microsoft.sqlserver:mssql-jdbc)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime:4)
BuildRequires:  mvn(com.sun.istack:istack-commons-tools)
BuildRequires:  mvn(com.sun.xml.bind.external:relaxng-datatype)
BuildRequires:  mvn(com.sun.xml.bind.external:rngom)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.smallrye:jandex)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.hibernate.models:hibernate-models)
BuildRequires:  mvn(org.jboss.jdeparser:jdeparser)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.patrodyne.jvnet:hisrc-basicjaxb-plugins)
BuildRequires:  mvn(org.patrodyne.jvnet:hisrc-basicjaxb-runtime)
BuildRequires:  mvn(org.patrodyne.jvnet:hisrc-basicjaxb-swixml)
BuildRequires:  mvn(org.patrodyne.jvnet:hisrc-basicjaxb-tools)
BuildRequires:  mvn(org.postgresql:postgresql)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(tools.jackson.core:jackson-core)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-xml)

%description
Hibernate ORM maps Java classes to database tables and implements the
Jakarta Persistence API. It includes the query language, schema generation
and management of entity state and transactions.

%package processor
Summary:        Hibernate metamodel annotation processor

%description processor
Hibernate Processor generates the Jakarta Persistence static metamodel
and checks queries during compilation.

%package community-dialects
Summary:        Community database dialects for Hibernate

%description community-dialects
Hibernate Community Dialects adds support for additional database
engines to Hibernate ORM.

%package envers
Summary:        Hibernate ORM entity history and auditing

%description envers
Hibernate Envers tracks and queries historical versions of entities.

%package scan-jandex
Summary:        Jandex scanner for Hibernate

%description scan-jandex
This extension discovers annotated classes by reading Jandex indexes.

%package c3p0
Summary:        c3p0 connection pool integration for Hibernate

%description c3p0
This extension makes the c3p0 JDBC connection pool available to Hibernate.

%package hikaricp
Summary:        HikariCP connection pool integration for Hibernate

%description hikaricp
This extension makes the HikariCP connection pool available to Hibernate.

%package jcache
Summary:        JCache integration for Hibernate

%description jcache
This extension lets Hibernate use JCache providers for caching entities
and query results.

%package jfr
Summary:        Java Flight Recorder events for Hibernate

%description jfr
Hibernate JFR records database, session and cache operations as Java
Flight Recorder events.

%package micrometer
Summary:        Micrometer instrumentation for Hibernate

%description micrometer
Hibernate Micrometer exports Hibernate statistics as Micrometer metrics.

%package vector
Summary:        Vector types and functions for Hibernate

%description vector
Hibernate Vector supports dense and sparse vectors and database distance
functions in persistence queries.

%package graalvm
Summary:        GraalVM Native Image configuration for Hibernate

%description graalvm
This extension registers Hibernate classes for reflection and configures
class initialization when building a GraalVM native image.

%prep
%autosetup -p1 -n hibernate-orm-%{tag}
# The upstream Gradle build publishes one POM for each library and a BOM.
cp -p %{SOURCE1} hibernate-platform/pom.xml
cp -p %{SOURCE2} hibernate-core/pom.xml
cp -p %{SOURCE3} tooling/metamodel-generator/pom.xml
cp -p %{SOURCE4} hibernate-community-dialects/pom.xml
cp -p %{SOURCE5} hibernate-envers/pom.xml
cp -p %{SOURCE6} hibernate-scan-jandex/pom.xml
cp -p %{SOURCE7} hibernate-c3p0/pom.xml
cp -p %{SOURCE8} hibernate-hikaricp/pom.xml
cp -p %{SOURCE9} hibernate-jcache/pom.xml
cp -p %{SOURCE10} hibernate-jfr/pom.xml
cp -p %{SOURCE11} hibernate-micrometer/pom.xml
cp -p %{SOURCE12} hibernate-vector/pom.xml
cp -p %{SOURCE13} hibernate-graalvm/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.hibernate.orm</groupId>
  <artifactId>hibernate-orm-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>hibernate-platform</module>
    <module>hibernate-core</module>
    <module>tooling/metamodel-generator</module>
    <module>hibernate-community-dialects</module>
    <module>hibernate-envers</module>
    <module>hibernate-scan-jandex</module>
    <module>hibernate-c3p0</module>
    <module>hibernate-hikaricp</module>
    <module>hibernate-jcache</module>
    <module>hibernate-jfr</module>
    <module>hibernate-micrometer</module>
    <module>hibernate-vector</module>
    <module>hibernate-graalvm</module>
  </modules>
</project>
EOF
%mvn_package :hibernate-orm-reactor __noinstall
# The binary JSON codecs import the Oracle JDBC SDK. Keep the standard
# JSON bindings and compile the optional driver hooks without that SDK.
rm hibernate-core/src/main/java/org/hibernate/dialect/OracleOson*.java     hibernate-core/src/main/java/org/hibernate/type/format/OsonDocument{Reader,Writer}.java

%pom_xpath_set -r "pom:dependency/pom:scope[text()='runtime']" compile
%pom_change_dep -r jakarta.persistence:jakarta.persistence-api ::3
%pom_change_dep -r jakarta.transaction:jakarta.transaction-api ::2
%pom_change_dep -r jakarta.xml.bind:jakarta.xml.bind-api ::4
%pom_change_dep -r org.glassfish.jaxb:jaxb-runtime ::4
%pom_change_dep -r jakarta.validation:jakarta.validation-api ::3
%pom_change_dep -r jakarta.annotation:jakarta.annotation-api ::3
# The grammar is regenerated by the distribution ANTLR on each build.
%pom_change_dep -r org.antlr:antlr4-runtime ::any

# Preserve the module names and implementation version expected by Hibernate.
for library in core processor community-dialects envers scan-jandex c3p0 hikaricp jcache jfr micrometer vector graalvm; do
    dir=hibernate-$library
    if test "$library" = processor; then
        dir=tooling/metamodel-generator
    fi
    if test "$library" != core; then
        %mvn_package ":hibernate-$library" "$library"
    fi
    %pom_add_plugin :maven-jar-plugin "$dir" "
        <configuration><archive><manifestEntries>
          <Automatic-Module-Name>org.hibernate.orm.${library//-/.}</Automatic-Module-Name>
          <Implementation-Version>%{version}</Implementation-Version>
          <Specification-Version>%{version}</Specification-Version>
        </manifestEntries></archive></configuration>"
    %pom_add_dep org.checkerframework:checker-qual:any:provided "$dir"
    %pom_add_dep org.jboss.logging:jboss-logging-annotations:any:provided "$dir"
    %pom_add_dep org.jboss.logging:jboss-logging-processor:any:provided "$dir"
    %pom_add_plugin :maven-compiler-plugin "$dir" '
        <configuration><annotationProcessors>
          <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
        </annotationProcessors></configuration>'
done
%pom_xpath_inject pom:manifestEntries '<Main-Class>org.hibernate.Version</Main-Class>' hibernate-core

# Compile the optional mapping integrations, leaving their runtime
# providers to the embedding application.
for dep in com.fasterxml.jackson.core:jackson-annotations:any \
           com.fasterxml.jackson.core:jackson-core:any \
           com.fasterxml.jackson.core:jackson-databind:any \
           com.fasterxml.jackson.dataformat:jackson-dataformat-xml:any \
           jakarta.enterprise:jakarta.enterprise.cdi-api:any \
           jakarta.json.bind:jakarta.json.bind-api:any \
           jakarta.json:jakarta.json-api:any \
           jakarta.validation:jakarta.validation-api:3 \
           org.postgresql:postgresql:any \
           tools.jackson.core:jackson-core:any \
           tools.jackson.core:jackson-databind:any \
           tools.jackson.dataformat:jackson-dataformat-xml:any; do
    %pom_add_dep "$dep:provided" hibernate-core
done
%pom_add_dep jakarta.annotation:jakarta.annotation-api:3:provided hibernate-envers
%pom_add_dep com.microsoft.sqlserver:mssql-jdbc:any:provided hibernate-vector
%pom_add_dep org.hibernate.orm:hibernate-core:%{version}:provided hibernate-graalvm
%pom_add_dep org.graalvm.sdk:nativeimage:any:provided hibernate-graalvm

%build -p
# Generate the Hibernate grammars and the JAXB XML bindings from source.
pushd hibernate-core/src/main
# BasicJAXB 3 identifies its XJC extensions by URN.
sed -i -E 's|http://jvnet.org/basicjaxb/xjc/([a-z]+)|urn:jvnet.org:basicjaxb:xjc:\1|g' \
    xjb/*.xjb resources/org/hibernate/xsd/{cfg,mapping}/*.xsd
generated=$PWD/java
for grammar in antlr/org/hibernate/grammars/*; do
    out="$generated/${grammar#antlr/}"
    mkdir -p "$out"
    (cd "$grammar" && antlr4 -visitor -long-messages -o "$out" *Lexer.g4 *Parser.g4)
done

cp=$(xmvn-resolve -c     com.github.javaparser:javaparser-core \
    com.sun.istack:istack-commons-runtime:4 \
    com.sun.istack:istack-commons-tools \
    com.sun.xml.bind.external:relaxng-datatype \
    com.sun.xml.bind.external:rngom \
    com.sun.xml.dtd-parser:dtd-parser \
    commons-beanutils:commons-beanutils \
    commons-collections:commons-collections \
    commons-io:commons-io \
    jakarta.activation:jakarta.activation-api:2 \
    jakarta.xml.bind:jakarta.xml.bind-api:4 \
    org.apache.commons:commons-lang3 \
    org.glassfish.jaxb:codemodel \
    org.glassfish.jaxb:jaxb-core \
    org.glassfish.jaxb:jaxb-runtime:4 \
    org.glassfish.jaxb:jaxb-xjc \
    org.glassfish.jaxb:txw2:4 \
    org.glassfish.jaxb:xsom \
    org.patrodyne.jvnet:hisrc-basicjaxb-plugins \
    org.patrodyne.jvnet:hisrc-basicjaxb-runtime \
    org.patrodyne.jvnet:hisrc-basicjaxb-swixml \
    org.patrodyne.jvnet:hisrc-basicjaxb-tools \
    org.slf4j:slf4j-api:2)
compile_schema() {
    xsd="resources/org/hibernate/xsd/$1.xsd"
    xjb="xjb/$2-bindings.xjb"
    shift 2
    java -cp "$cp" com.sun.tools.xjc.Driver -d "$generated" -b "$xjb"         -extension -no-header -npa "$@" "$xsd"
}
compile_schema cfg/legacy-configuration-4.0 hbm-configuration
compile_schema mapping/legacy-mapping-4.0 hbm-mapping -Xinheritance -Xsimplify
compile_schema cfg/configuration-3.2.0 configuration -Xinheritance -Xsimplify
compile_schema mapping/mapping-7.0 mapping -Xinheritance -Xsimplify
popd

%files -f .mfiles
%doc README.adoc AUTHORS.txt
%license LICENSE.txt

%files processor -f .mfiles-processor
%license LICENSE.txt

%files community-dialects -f .mfiles-community-dialects
%license LICENSE.txt

%files envers -f .mfiles-envers
%license LICENSE.txt

%files scan-jandex -f .mfiles-scan-jandex
%license LICENSE.txt

%files c3p0 -f .mfiles-c3p0
%license LICENSE.txt

%files hikaricp -f .mfiles-hikaricp
%license LICENSE.txt

%files jcache -f .mfiles-jcache
%license LICENSE.txt

%files jfr -f .mfiles-jfr
%license LICENSE.txt

%files micrometer -f .mfiles-micrometer
%license LICENSE.txt

%files vector -f .mfiles-vector
%license LICENSE.txt

%files graalvm -f .mfiles-graalvm
%license LICENSE.txt

%changelog
%autochangelog
