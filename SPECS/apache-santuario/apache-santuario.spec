# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-santuario
Version:        2.3.4
Release:        %autorelease
Summary:        Apache XML Security for Java
License:        Apache-2.0
URL:            https://santuario.apache.org/
VCS:            git:https://github.com/apache/santuario-xml-security-java.git
#!RemoteAsset:  sha256:395f14fa889cb41e33604a53ab1010261cbd0ef83bf18d14a386ee6b7617d1e6
Source0:        https://codeload.github.com/apache/santuario-xml-security-java/tar.gz/refs/tags/xmlsec-%{version}#/santuario-xml-security-java-xmlsec-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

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
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache:apache:pom:30)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Santuario implements XML Signature and XML Encryption for Java
applications. It includes both DOM and streaming XML security APIs.

%prep
%autosetup -n santuario-xml-security-java-xmlsec-%{version}
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :modernizer-maven-plugin
%pom_remove_plugin :maven-jaxb2-plugin
%pom_remove_plugin :replacer
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_remove pom:annotationProcessorPaths
%pom_xpath_remove pom:compilerArgs
%pom_xpath_remove pom:profiles
%pom_add_dep javax.xml.bind:jaxb-api
%pom_add_dep org.glassfish.jaxb:jaxb-runtime:any:runtime

# Generate the upstream bindings with the packaged XJC. Keep the library's
# javax JAXB API for consumers of the 2.x release.
bindings=src/main/resources/bindings
cp -r "$bindings" target-bindings
cp -r src/main/resources/schemas .
sed -i -e 's|http://java.sun.com/xml/ns/jaxb|https://jakarta.ee/xml/ns/jaxb|g' \
    -e 's/version="2.1"/version="3.0"/' target-bindings/*.xjb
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
    schemas/security-config.xsd target-bindings/schemas/{exc-c14n,xmldsig-core-schema,xmldsig11-schema,xenc-schema,xenc-schema-11,rsa-pss}.xsd
find src/main/java/org/apache/xml/security/{binding,configuration} -name '*.java' \
    -exec sed -i 's/jakarta\.xml\.bind/javax.xml.bind/g' {} +

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
