# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           modello
Version:        2.1.2
Release:        %autorelease
Summary:        Data model and code generators for Maven projects
License:        MIT AND Apache-2.0 AND Plexus
URL:            https://codehaus-plexus.github.io/modello/
VCS:            git:https://github.com/codehaus-plexus/modello.git
#!RemoteAsset:  sha256:1f78f7a929ae6f98f5d4294fd318deb9ca23371752e01b0e1be7f74468950619
Source0:        https://codeload.github.com/codehaus-plexus/modello/tar.gz/refs/tags/modello-%{version}#/modello-modello-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-build-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-compiler-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-compiler-javac)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.dom4j:dom4j)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.jsoup:jsoup)
BuildRequires:  mvn(org.xmlunit:xmlunit-core)
BuildRequires:  mvn(org.yaml:snakeyaml)
BuildRequires:  mvn(xerces:xercesImpl)
BuildRequires:  mvn(xml-apis:xml-apis)

%description
Modello generates Java sources, XML schemas, model documentation and
readers and writers for a variety of data formats.

%package tests
Summary:        Tests and Java compilation helpers for Modello generators
Requires:       %{name} = %{version}-%{release}

%description tests
These classes compile generated sources and verify the output of Modello
generator plugins.

%prep
%autosetup -n modello-modello-%{version}
install -pm 0644 %{SOURCE1} LICENSE-2.0.txt
# The core uses the Guice API. The historical Sisu fork is no longer needed.
%pom_remove_dep org.sonatype.sisu:sisu-guice modello-core
%pom_add_dep com.google.inject:guice modello-core
# Persistence 2.2 still exposes javax.persistence for generated test models.
%pom_change_dep javax.persistence:persistence-api jakarta.persistence:jakarta.persistence-api:any:test modello-plugins/modello-plugin-java
# The generated writer imports org.jdom2, now published as jdom2.
%pom_change_dep org.jdom:jdom org.jdom:jdom2:any:test modello-plugins/modello-plugin-jdom
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-enforcer-plugin

# The generated-source tests assemble their own javac class path by artifact
# name. The distribution Plexus XML implementation has no Maven 4 dependency.
sed -i '/addDependency("org.apache.maven", "maven-api-xml");/d
        /addDependency("org.apache.maven", "maven-xml-impl");/d' \
    modello-test/src/main/java/org/codehaus/modello/AbstractModelloJavaGeneratorTest.java
sed -i 's/addDependency("javax.persistence", "persistence-api")/addDependency("jakarta.persistence", "jakarta.persistence-api")/' \
    modello-plugins/modello-plugin-java/src/test/java/org/codehaus/modello/plugin/java/AnnotationsJavaGeneratorTest.java
sed -i 's/addDependency("org.jdom", "jdom")/addDependency("org.jdom", "jdom2")/' \
    modello-plugins/modello-plugin-jdom/src/test/java/org/codehaus/modello/plugin/jdom/FeaturesJDOMGeneratorTest.java

%mvn_package :modello-test tests

%files -f .mfiles
%doc README.md
%license LICENSE.txt LICENSE-2.0.txt

%files tests -f .mfiles-tests

%changelog
%autochangelog
