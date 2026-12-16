# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jpmml-model
Version:        1.7.1
Release:        %autorelease
Summary:        Java class model for Predictive Model Markup Language
License:        BSD-3-Clause
URL:            https://github.com/jpmml/jpmml-model
VCS:            git:https://github.com/jpmml/jpmml-model.git
#!RemoteAsset:  sha256:9036caf630b5f3b2fbe580b3f3723de68c565784bdfc14ad24576c2892876e6c
Source0:        https://codeload.github.com/jpmml/jpmml-model/tar.gz/refs/tags/%{version}#/jpmml-model-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  libxslt
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime:4)
BuildRequires:  mvn(com.sun.istack:istack-commons-tools)
BuildRequires:  mvn(com.sun.xml.bind.external:relaxng-datatype)
BuildRequires:  mvn(com.sun.xml.bind.external:rngom)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.eclipse.persistence:org.eclipse.persistence.core)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JPMML-Model provides Java classes for representing predictive models
in PMML. It supports XML serialization, validation and traversal of
model objects. The package includes the optional instrumentation agent
used by the memory measurement visitor.

%prep
%autosetup

# The model includes the JAXB serializer. Its memory visitor also uses
# the instrumentation provider from the agent in the same release.
%pom_xpath_remove "pom:modules/pom:module[.!='pmml-agent' and .!='pmml-model']"
%pom_xpath_remove "pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId!='maven-jar-plugin']"
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-compiler-plugin']"
%pom_remove_plugin :animal-sniffer-maven-plugin pmml-agent
%pom_xpath_remove "pom:project/pom:build" pmml-model
%pom_xpath_remove "pom:project/pom:profiles" pmml-model
%pom_remove_dep org.junit.jupiter:junit-jupiter-api pmml-model

# The distribution carries a newer Jackson 2 release than the upstream range.
%pom_xpath_set "pom:dependency[pom:groupId='com.fasterxml.jackson.core']/pom:version" any

# Only the two OXM marker annotations come from EclipseLink. Use the
# Jakarta API and the GlassFish implementation for JAXB serialization.
%pom_change_dep org.eclipse.persistence:org.eclipse.persistence.moxy org.eclipse.persistence:org.eclipse.persistence.core:any:provided pmml-model
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4 pmml-model
%pom_change_dep org.glassfish.jaxb:jaxb-runtime ::4:runtime pmml-model
%pom_add_dep org.glassfish.jaxb:jaxb-core pmml-model

# Use the same JAXB naming API throughout the upstream XJC plugins.
sed -i 's/com.sun.istack.build.NameConverter/org.glassfish.jaxb.core.api.impl.NameConverter/' \
    pmml-xjc/src/main/java/org/jpmml/xjc/{Jackson,Visitor}Plugin.java

%build -p
# Build the upstream plugins before running XJC on the customized schema.
xjc_cp=$(xmvn-resolve -c \
    com.fasterxml.jackson.core:jackson-annotations com.fasterxml.jackson.core:jackson-core \
    com.fasterxml.jackson.core:jackson-databind com.sun.istack:istack-commons-runtime:4 \
    com.sun.istack:istack-commons-tools com.sun.xml.bind.external:relaxng-datatype \
    com.sun.xml.bind.external:rngom com.sun.xml.dtd-parser:dtd-parser \
    jakarta.activation:jakarta.activation-api:2 jakarta.xml.bind:jakarta.xml.bind-api:4 \
    org.eclipse.persistence:org.eclipse.persistence.core org.glassfish.jaxb:codemodel \
    org.glassfish.jaxb:jaxb-core org.glassfish.jaxb:jaxb-runtime:4 \
    org.glassfish.jaxb:jaxb-xjc org.glassfish.jaxb:txw2:4 org.glassfish.jaxb:xsom)
mkdir plugins
javac -cp "$xjc_cp" -d plugins pmml-xjc/src/main/java/org/jpmml/xjc/*.java
cp -a pmml-xjc/src/main/resources/META-INF plugins/

# Ship the public schema before applying the JAXB-only refinements.
model=pmml-model/src/main
mkdir -p "$model/resources" schema bindings
for file in pmml.xsd pmml.xjb; do
    xsltproc --nonet -o "schema/$file" "$model/xsl/pmml.xsl" "$model/schema/$file"
    xsltproc --nonet -o "bindings/$file" "$model/xsl/pmml-jaxb.xsl" "schema/$file"
done
cp -p schema/pmml.xsd "$model/resources/"
java -cp "plugins:$xjc_cp" com.sun.tools.xjc.Driver -extension -no-header -npa \
    -Xinheritance -Xpmml -Xjackson -Xannotate -XcopyConstructor -XvalueConstructor \
    -Xvisitor -Xno-javadoc -d "$model/java" -b bindings/pmml.xjb bindings/pmml.xsd

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
