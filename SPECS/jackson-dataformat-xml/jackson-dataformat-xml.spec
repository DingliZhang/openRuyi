# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-dataformat-xml
Version:        2.23.1
Release:        %autorelease
Summary:        Jackson streaming and data binding support for XML
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-dataformat-xml
VCS:            git:https://github.com/FasterXML/jackson-dataformat-xml.git
#!RemoteAsset:  sha256:2e25a8b06f78c19f34c876fd0c6d063abccc44a141d9e2280fad983cb2e8199d
Source0:        https://codeload.github.com/FasterXML/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)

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
