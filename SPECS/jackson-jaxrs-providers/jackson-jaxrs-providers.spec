# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-jaxrs-providers
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson providers for the Java RESTful Web Services API
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-jaxrs-providers
VCS:            git:https://github.com/FasterXML/jackson-jaxrs-providers.git
#!RemoteAsset:  sha256:da0218ad1caa19d89bf84941c5fc9a170cafcd5276dc8d29da88db79d313515d
Source0:        https://codeload.github.com/FasterXML/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(javax.ws.rs:javax.ws.rs-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Message body readers and writers for JSON, XML, YAML, Smile and CBOR
with support for the javax.ws.rs API.

%prep
%autosetup -n %{name}-%{name}-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin
# Use the module name exported by the installed JAX-RS 2 API.
sed -i '/requires static .*[.]ws[.]rs/ { /requires static java[.]ws[.]rs;/!d; }' \
    */src/moditect/module-info.java

%build -a
modules=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind \
    com.fasterxml.jackson.module:jackson-module-jaxb-annotations \
    com.fasterxml.jackson.dataformat:jackson-dataformat-{cbor,smile,xml,yaml} \
    javax.ws.rs:javax.ws.rs-api javax.xml.bind:jaxb-api jakarta.activation:jakarta.activation-api \
    org.codehaus.woodstox:stax2-api org.yaml:snakeyaml)
for dir in base datatypes json cbor smile xml yaml; do
    descriptor=$dir/src/moditect/module-info.java
    module=$(awk '$1 == "module" {print $2}' "$descriptor")
    javac --release 11 --module-version %{version} --module-path "$modules" \
        --patch-module "$module=$dir/target/classes" \
        -d "$dir/target/module-info/META-INF/versions/11" "$descriptor"
    echo 'Multi-Release: true' > "$dir/target/module-info.mf"
    jar --update --file "$dir"/target/*-%{version}.jar --manifest "$dir/target/module-info.mf" \
        -C "$dir/target/module-info" META-INF/versions/11/module-info.class
    if [ "$dir" = base ]; then
        modules="$modules:base/target/jackson-jaxrs-base-%{version}.jar"
    fi
done

%files -f .mfiles
%doc README.md
%license LICENSE json/src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
