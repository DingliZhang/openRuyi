# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-module-jsonschema
Version:        2.23.1
Release:        %autorelease
Summary:        JSON Schema generation for Jackson
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-module-jsonSchema
VCS:            git:https://github.com/FasterXML/jackson-module-jsonSchema.git
#!RemoteAsset:  sha256:da56c75aa270bd8659c57fb8f3cf64f46cf0ba4e3dbfcde6f2b13d0a6bfaf0df
Source0:        https://codeload.github.com/FasterXML/jackson-module-jsonSchema/tar.gz/refs/tags/jackson-module-jsonSchema-parent-%{version}#/jackson-module-jsonSchema-jackson-module-jsonSchema-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
This Jackson module generates JSON Schema documents from Java types and
Java Bean Validation annotations.

%prep
%autosetup -n jackson-module-jsonSchema-jackson-module-jsonSchema-parent-%{version}
# The system Bean Validation API uses the javax namespace.
%pom_disable_module jakarta
%pom_remove_dep junit:junit
%pom_remove_plugin :maven-surefire-plugin javax
%pom_remove_plugin :cyclonedx-maven-plugin javax
%pom_remove_plugin :gradle-module-metadata-maven-plugin javax
%pom_remove_plugin :moditect-maven-plugin javax
sed -i 's/requires validation.api;/requires java.validation;/' javax/src/moditect/module-info.java

%build -a
modules=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind \
    javax.validation:validation-api)
javac --release 9 --module-version %{version} --module-path "$modules" \
    --patch-module com.fasterxml.jackson.module.jsonSchema=javax/target/classes \
    -d javax/target/module-info/META-INF/versions/9 javax/src/moditect/module-info.java
echo 'Multi-Release: true' > javax/target/module-info.mf
jar --update --file javax/target/*-%{version}.jar --manifest javax/target/module-info.mf \
    -C javax/target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
