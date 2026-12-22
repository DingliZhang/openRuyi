# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jaxws-rt
Version:        2.3.7
Release:        %autorelease
Summary:        Java XML web services runtime for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/metro-jax-ws
VCS:            git:https://github.com/eclipse-ee4j/metro-jax-ws.git
#!RemoteAsset:  sha256:2fea3bd40a9b1bf710a9ed960676154bf8e63cec5392ae098968f3d0db2b6be0
Source0:        https://codeload.github.com/eclipse-ee4j/metro-jax-ws/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(com.sun.istack:istack-commons-maven-plugin)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime)
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(com.sun.xml.fastinfoset:FastInfoset)
BuildRequires:  mvn(com.sun.xml.messaging.saaj:saaj-impl)
BuildRequires:  mvn(com.sun.xml.stream.buffer:streambuffer)
BuildRequires:  mvn(com.sun.xml.ws:policy)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.jws:jakarta.jws-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.soap:jakarta.xml.soap-api)
BuildRequires:  mvn(jakarta.xml.ws:jakarta.xml.ws-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.8)
BuildRequires:  mvn(org.glassfish.external:management-api)
BuildRequires:  mvn(org.glassfish.gmbal:gmbal-api-only)
BuildRequires:  mvn(org.glassfish.ha:ha-api)
BuildRequires:  mvn(org.glassfish.pfl:pfl-tf)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-bom:pom:)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.jvnet.mimepull:mimepull)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
The Metro runtime provides SOAP and HTTP bindings, servlet adapters and
Fast Infoset support for the Java API for XML Web Services.

%prep
%autosetup -n metro-jax-ws-%{version}
mv jaxws-ri/{pom.xml,boms,runtime,bundles,src} .
# Build the four runtime components and their public bundle from one
# source tree. Keep the parent BOMs and the message-bundle generator.
%pom_xpath_replace pom:modules '
  <modules>
    <module>boms/bom</module>
    <module>boms/bom-ext</module>
    <module>runtime/rt</module>
    <module>runtime/rt-fi</module>
    <module>runtime/servlet</module>
    <module>runtime/httpspi-servlet</module>
    <module>bundles/jaxws-rt</module>
  </modules>'
%pom_xpath_remove pom:profiles
%pom_xpath_remove pom:build/pom:plugins
%pom_xpath_remove "pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId!='istack-commons-maven-plugin']"
%pom_xpath_remove pom:build/pom:plugins runtime/rt
%pom_xpath_remove -f pom:build runtime/{rt-fi,servlet,httpspi-servlet} bundles/jaxws-rt
%pom_add_plugin com.sun.istack:istack-commons-maven-plugin runtime/rt

# The Java 9 sources use the JDK catalog API and are valid on current JDKs.
cp -a runtime/rt/src/main/java-mr/9/. runtime/rt/src/main/java/
# The upstream Java 9 class is stored outside its package directory.
mv runtime/rt/src/main/java/com/sun/xml/ws/{server,api/server}/SDDocumentSource.java
rm runtime/{rt,rt-fi,servlet,httpspi-servlet}/src/main/java/module-info.java bundles/jaxws-rt/src/main/java/module-info.java
sed -i 's/com.sun.xml.ws.org.objectweb.asm/org.objectweb.asm/g' \
    runtime/rt/src/main/java/com/sun/xml/ws/model/WrapperBeanGenerator.java
%pom_add_dep org.ow2.asm:asm runtime/rt bundles/jaxws-rt
%pom_add_dep com.sun.istack:istack-commons-runtime runtime/rt
%pom_add_dep org.glassfish.pfl:pfl-tf:any runtime/rt
%pom_change_dep jakarta.annotation:jakarta.annotation-api javax.annotation:javax.annotation-api:any
%pom_change_dep -r jakarta.servlet:jakarta.servlet-api javax.servlet:javax.servlet-api:any
for part in runtime/rt bundles/jaxws-rt; do
    %pom_change_dep com.sun.xml.bind:jaxb-impl org.glassfish.jaxb:jaxb-runtime:any "$part"
    %pom_change_dep com.sun.mail:jakarta.mail com.sun.mail:javax.mail:any "$part"
    %pom_change_dep com.sun.org.apache.xml.internal:resolver xml-resolver:xml-resolver:any:provided "$part"
done

# Use the reactor binaries rather than fetching the corresponding sources
# from Maven Central for a second compilation.
%pom_add_plugin :maven-dependency-plugin bundles/jaxws-rt '
  <executions>
    <execution>
      <id>assemble-runtime</id>
      <phase>prepare-package</phase>
      <goals><goal>unpack-dependencies</goal></goals>
      <configuration>
        <includeGroupIds>com.sun.xml.ws</includeGroupIds>
        <includeArtifactIds>rt,rt-fi,servlet,httpspi-servlet</includeArtifactIds>
        <outputDirectory>${project.build.outputDirectory}</outputDirectory>
      </configuration>
    </execution>
  </executions>'
%mvn_package :rt __noinstall
%mvn_package :rt-fi __noinstall
%mvn_package :servlet __noinstall
%mvn_package :httpspi-servlet __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
