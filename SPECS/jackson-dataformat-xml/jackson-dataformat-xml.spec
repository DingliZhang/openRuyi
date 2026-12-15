# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-dataformat-xml
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson streaming and data binding support for XML
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-dataformat-xml
VCS:            git:https://github.com/FasterXML/jackson-dataformat-xml.git
#!RemoteAsset:  sha256:f56f906115bead99e5d308a7d3008696927c712e57dc7506828f76c082732967
Source0:        https://codeload.github.com/FasterXML/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dmaven.compiler.testRelease=17

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jakarta-xmlbind-annotations)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
The Jackson XML module maps Java objects to and from XML documents.
It uses the StAX API with Woodstox and supports Jackson annotations
for XML elements, attributes, names and namespaces.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :gradle-module-metadata-maven-plugin
%pom_remove_plugin :moditect-maven-plugin
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api jakarta.xml.bind:jakarta.xml.bind-api:4:test
# Run the non-Woodstox regression tests against the JDK's built-in StAX
# provider. newDefaultFactory bypasses service discovery of Woodstox.
%pom_remove_dep com.sun.xml.stream:sjsxp
sed -i -e 's/com.sun.xml.stream.ZephyrParserFactory/javax.xml.stream.XMLInputFactory/' \
    -e 's/com.sun.xml.stream.ZephyrWriterFactory/javax.xml.stream.XMLOutputFactory/' \
    -e 's/new ZephyrParserFactory()/XMLInputFactory.newDefaultFactory()/' \
    -e 's/new ZephyrWriterFactory()/XMLOutputFactory.newDefaultFactory()/' \
    src/test/java/com/fasterxml/jackson/dataformat/xml/interop/NonWoodstoxStaxImpl482Test.java
# Keep the Java 17 test sources separate from the Java 8 library.
%pom_xpath_remove 'pom:profile[pom:id="java17"]/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:release'
# --add-opens is a runtime option and remains on the Surefire command line.
%pom_xpath_remove 'pom:compilerArgs/pom:arg[contains(text(),"add-opens=")]'

%build -a
modules=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind \
    org.codehaus.woodstox:stax2-api)
javac --release 9 --module-version %{version} --module-path "$modules" \
    --patch-module com.fasterxml.jackson.dataformat.xml=target/classes \
    -d target/module-info/META-INF/versions/9 src/moditect/module-info.java
echo 'Multi-Release: true' > target/module-info.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/module-info.mf \
    -C target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
