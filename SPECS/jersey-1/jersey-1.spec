# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jersey-1
Version:        1.19.3
Release:        %autorelease
Summary:        Jersey implementation of the JAX-RS 1 client and server APIs
License:        CDDL-1.1 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/javaee/jersey-1.x
VCS:            git:https://github.com/javaee/jersey-1.x.git
#!RemoteAsset:  sha256:74c0571848053e3c51523973aec82efd31535bd1bcf6afab028b045f5adb5dbc
Source0:        https://codeload.github.com/javaee/jersey-1.x/tar.gz/refs/tags/%{version}#/jersey1-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.sun.istack:istack-commons-maven-plugin)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime:4)
BuildRequires:  mvn(com.sun.istack:istack-commons-tools)
BuildRequires:  mvn(com.sun.xml.bind.external:relaxng-datatype)
BuildRequires:  mvn(com.sun.xml.bind.external:rngom)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.enterprise:cdi-api:2)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.mail:javax.mail-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(javax.ws.rs:jsr311-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(net.java:jvnet-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.moxy)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.jvnet.mimepull:mimepull)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)

%patchlist
# 1.19.3 is the last upstream tag. Include the subsequent HTTP,
# OSGi and CDI production fixes from the archived 1.x repository.
1000-fix-bad-request-response.patch
# Synchronize OsgiRegistry class-to-bundle lookups for JERSEY-3180.
1001-synchronize-osgi-cache.patch
# CDI Extension Fix on Master for Weld 1.1.32.Final.
1002-fix-cdi-extension-lookup.patch
# Use the system Jackson 2 API for Jersey JSON.
2000-use-system-jackson.patch
# Update JSON bindings for Jettison 1.5 and EclipseLink 2.7.
2001-use-system-xml-bindings.patch
# Implement the CDI 2 typed annotation lookup.
2002-support-cdi-repeatable-annotations.patch

%description
Jersey 1 implements the original Java REST API. Its com.sun.jersey
modules provide HTTP clients, servlet support, WADL, JSON and multipart
message providers. Use the JSR 311 API with this provider.

%prep
%autosetup -N -n jersey-1.x-%{version} -p1
# Normalize upstream line endings before applying the backports.
sed -i 's/\r$//;s/[ \t]*$//' \
    jersey-server/src/main/java/com/sun/jersey/server/impl/model/HttpHelper.java \
    jersey-core/src/main/java/com/sun/jersey/core/osgi/OsgiRegistry.java \
    jersey-servlet/src/main/java/com/sun/jersey/server/impl/cdi/Utils.java \
    jersey-json/src/main/java/com/sun/jersey/json/impl/{MoxyXmlStructure,JSONTransformer}.java
%autopatch -p1
rm legal/maintenance/lib/*.jar
%pom_xpath_remove pom:project/pom:profiles
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='contribs' or .='jersey-core' or .='jersey-client' or .='jersey-server' or .='jersey-servlet' or .='jersey-json')]"
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='jersey-multipart' or .='jersey-guice')]" contribs
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :cobertura-maven-plugin
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_xpath_remove pom:configuration/pom:source
%pom_xpath_remove pom:configuration/pom:target
%pom_xpath_inject pom:project/pom:properties '<maven.compiler.release>8</maven.compiler.release><buildNumber>%{release}</buildNumber>'

# Generate OSGi headers without copying classes from dependency bundles.
%pom_xpath_set "pom:execution[pom:id='osgi-bundle']/pom:phase" process-classes
%pom_xpath_set "pom:execution[pom:id='osgi-bundle']/pom:goals/pom:goal" manifest
%pom_xpath_inject pom:configuration/pom:archive '<manifestFile>${project.build.outputDirectory}/META-INF/MANIFEST.MF</manifestFile>'

modules=(jersey-{core,client,server,servlet,json} contribs/jersey-{multipart,guice})
%pom_xpath_remove "pom:profiles/pom:profile[pom:id!='default']" "${modules[@]}"
%pom_remove_plugin :maven-source-plugin "${modules[@]}"
for mod in "${modules[@]}"; do
    mkdir -p "$mod/src/main/java/META-INF"
    echo '%{version}' > "$mod/src/main/java/META-INF/jersey-module-version"
done

# Standalone applications need the APIs used by the installed providers.
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any contribs/jersey-guice
%pom_change_dep :mail javax.mail:javax.mail-api:any:compile jersey-core
%pom_remove_dep :mail jersey-server
%pom_add_dep javax.activation:javax.activation-api:any jersey-core
%pom_change_dep :jaxb-api javax.xml.bind:jaxb-api:any:compile jersey-core jersey-server
%pom_change_dep :jsr250-api javax.annotation:javax.annotation-api:any:compile jersey-server
%pom_change_dep :osgi_R4_core org.osgi:org.osgi.core:any:provided jersey-client jersey-server jersey-servlet
# The multipart readers use the generic resource and dispatch APIs.
%pom_change_dep :jersey-grizzly2 com.sun.jersey:jersey-server:%{version} contribs/jersey-multipart

# Use the system iStack generator and localization runtime together.
%pom_xpath_set "pom:plugin/pom:artifactId[.='maven-istack-commons-plugin']" istack-commons-maven-plugin jersey-core jersey-json
%pom_xpath_remove pom:configuration/pom:localizationUtilitiesPkgName jersey-core jersey-json
%pom_add_dep com.sun.istack:istack-commons-runtime:any jersey-core

# The bundled ASM scanner predates current class file versions.
rm -r jersey-server/src/main/java/jersey/repackaged/org/objectweb/asm
sed -i -e '/jersey.repackaged.org.objectweb.asm/d' -e 's/com.sun.research.ws.wadl,$/com.sun.research.ws.wadl/' jersey-server/pom.xml
sed -i -e 's/jersey.repackaged.org.objectweb.asm/org.objectweb.asm/g' -e 's/Opcodes.ASM5/Opcodes.ASM9/g' \
    jersey-server/src/main/java/com/sun/jersey/spi/scanning/AnnotationScannerListener.java \
    jersey-servlet/src/main/java/com/sun/jersey/server/impl/cdi/BeanGenerator.java
%pom_add_dep org.ow2.asm:asm:any jersey-server

# Only the optional EJB component provider needs a Java EE container.
rm -r jersey-servlet/src/main/java/com/sun/jersey/server/impl/ejb
sed -i '/javax.ejb;/d; /javax.interceptor;/d' jersey-servlet/pom.xml
sed -i '/EJBComponentProviderFactoryInitilizer/d' jersey-servlet/src/main/java/com/sun/jersey/spi/container/servlet/WebComponent.java
%pom_remove_dep :javax.ejb jersey-servlet
%pom_remove_dep :ant jersey-servlet
%pom_change_dep :weld-osgi-bundle javax.enterprise:cdi-api:2:provided jersey-servlet
%pom_add_dep javax.inject:javax.inject:any:provided jersey-servlet
%pom_change_dep :persistence-api jakarta.persistence:jakarta.persistence-api:any:provided jersey-servlet
%pom_change_dep :jsp-api javax.servlet.jsp:javax.servlet.jsp-api:any:provided jersey-servlet

# Use the Jackson 2 services that support JAX-RS 1.
%pom_change_dep :jaxb-impl org.glassfish.jaxb:jaxb-runtime:any jersey-json
%pom_change_dep :jackson-core-asl com.fasterxml.jackson.core:jackson-core:any jersey-json
%pom_change_dep :jackson-mapper-asl com.fasterxml.jackson.core:jackson-databind:any jersey-json
%pom_change_dep :jackson-jaxrs com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider:any jersey-json
%pom_change_dep :jackson-xc com.fasterxml.jackson.module:jackson-module-jaxb-annotations:any jersey-json
find jersey-json/src/main/java -name '*.java' -exec sed -i \
    -e 's/org\.codehaus\.jackson\.jaxrs\./com.fasterxml.jackson.jaxrs.json./g' \
    -e 's/org\.codehaus\.jackson\./com.fasterxml.jackson.core./g' {} +

# XJC 4 generates the WADL model from the bundled schema and XML catalog.
# Jersey 1 uses the javax JAXB annotations at runtime.
%pom_remove_plugin :maven-jaxb-plugin jersey-server
# The local XML namespace schema needs no external DTD.
sed -i '/^<!DOCTYPE /d' jersey-server/etc/xml.xsd
xjc_cp=$(xmvn-resolve -c \
    com.sun.istack:istack-commons-runtime:4 com.sun.istack:istack-commons-tools \
    com.sun.xml.bind.external:relaxng-datatype com.sun.xml.bind.external:rngom \
    com.sun.xml.dtd-parser:dtd-parser jakarta.activation:jakarta.activation-api:2 \
    jakarta.xml.bind:jakarta.xml.bind-api:4 org.glassfish.jaxb:codemodel \
    org.glassfish.jaxb:jaxb-core org.glassfish.jaxb:jaxb-runtime:4 \
    org.glassfish.jaxb:jaxb-xjc org.glassfish.jaxb:txw2:4 org.glassfish.jaxb:xsom)
java -cp "$xjc_cp" com.sun.tools.xjc.Driver -no-header -catalog jersey-server/etc/catalog.xml \
    -p com.sun.research.ws.wadl -d jersey-server/src/main/java jersey-server/etc/wadl.xsd
sed -i 's/jakarta\.xml\.bind/javax.xml.bind/g' jersey-server/src/main/java/com/sun/research/ws/wadl/*.java

%files -f .mfiles
%license legal/LICENSE.txt

%changelog
%autochangelog
