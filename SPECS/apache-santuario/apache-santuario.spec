# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-santuario
Version:        4.0.4
Release:        %autorelease
Summary:        Apache XML Security for Java
License:        Apache-2.0
URL:            https://santuario.apache.org/
VCS:            git:https://github.com/apache/santuario-xml-security-java.git
#!RemoteAsset:  sha256:22a94f1aca20bf33fd0f654c39cf3d50cf26773dcaa16500696e2c90116741a1
Source0:        https://codeload.github.com/apache/santuario-xml-security-java/tar.gz/refs/tags/xmlsec-%{version}#/santuario-xml-security-java-xmlsec-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime:4)
BuildRequires:  mvn(com.sun.istack:istack-commons-tools)
BuildRequires:  mvn(com.sun.xml.bind.external:relaxng-datatype)
BuildRequires:  mvn(com.sun.xml.bind.external:rngom)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache:apache:pom:34)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)

%description
Apache Santuario implements XML Signature and XML Encryption for Java
applications. It includes both DOM and streaming XML security APIs.

%prep
%autosetup -n santuario-xml-security-java-xmlsec-%{version}
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :modernizer-maven-plugin
%pom_remove_plugin :jaxb30-maven-plugin
%pom_remove_plugin :replacer
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_remove pom:annotationProcessorPaths
%pom_xpath_remove pom:compilerArgs
%pom_xpath_remove pom:profiles
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4
%pom_change_dep jakarta.activation:jakarta.activation-api ::2
%pom_add_dep org.glassfish.jaxb:jaxb-runtime:4:runtime

# Build the upstream Jakarta bindings with the system XJC.
bindings=src/main/resources/bindings
cp -r "$bindings" target-bindings
cp -r src/main/resources/schemas .
xjc_cp=$(xmvn-resolve -c \
    com.sun.istack:istack-commons-runtime:4 com.sun.istack:istack-commons-tools \
    com.sun.xml.bind.external:relaxng-datatype com.sun.xml.bind.external:rngom \
    com.sun.xml.dtd-parser:dtd-parser jakarta.activation:jakarta.activation-api:2 \
    jakarta.xml.bind:jakarta.xml.bind-api:4 org.glassfish.jaxb:codemodel \
    org.glassfish.jaxb:jaxb-core org.glassfish.jaxb:jaxb-runtime:4 \
    org.glassfish.jaxb:jaxb-xjc org.glassfish.jaxb:txw2:4 org.glassfish.jaxb:xsom)
args=()
for binding in target-bindings/*.xjb; do
    args+=(-b "$binding")
done
java -cp "$xjc_cp" com.sun.tools.xjc.Driver -no-header -extension -nv \
    -catalog target-bindings/bindings.cat "${args[@]}" -d src/main/java \
    schemas/security-config.xsd target-bindings/schemas/{exc-c14n,xmldsig-core-schema,xmldsig11-schema,xenc-schema,xenc-schema-11,dsig-more_*}.xsd

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
