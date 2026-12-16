# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-modules-base
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson modules for XML Binding and Guice
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-modules-base
VCS:            git:https://github.com/FasterXML/jackson-modules-base.git
#!RemoteAsset:  sha256:c6e7d240f5900f76b67e521b80093ad59b751485c6d3a3eb51b21f32603f326d
Source0:        https://codeload.github.com/FasterXML/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -pl
BuildOption(build):  jaxb,jakarta-xmlbind,guice
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
Jackson base module metadata for the XML Binding annotation processors and Guice.

%package -n jackson-module-jaxb-annotations
Summary:        Jackson support for javax.xml.bind annotations

%description -n jackson-module-jaxb-annotations
The JAXB annotation introspector lets Jackson use Java XML Binding
annotations on classes when reading and writing JSON.

%package -n jackson-module-jakarta-xmlbind-annotations
Summary:        Jackson support for jakarta.xml.bind annotations

%description -n jackson-module-jakarta-xmlbind-annotations
The Jakarta annotation introspector lets Jackson use Jakarta XML Binding
annotations on classes when reading and writing JSON.

%package -n jackson-module-guice
Summary:        Jackson module for Guice injection

%description -n jackson-module-guice
This module lets Guice inject dependencies into Jackson deserializers.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin
%pom_xpath_set pom:version.xmlbind.api 4 jakarta-xmlbind
%pom_change_dep jakarta.activation:jakarta.activation-api jakarta.activation:jakarta.activation-api:2 jakarta-xmlbind
# Jakarta Activation 1.2 still exposes javax.activation, but uses the
# jakarta.activation module name.
sed -i 's/requires static java.activation;/requires static jakarta.activation;/' jaxb/src/moditect/module-info.java
%mvn_package :jackson-module-guice guice
%mvn_package :jackson-module-jaxb-annotations jaxb
%mvn_package :jackson-module-jakarta-xmlbind-annotations jakarta

%build -a
jackson=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind)
for dir in jaxb jakarta-xmlbind; do
    if [ "$dir" = jaxb ]; then
        xml=$(xmvn-resolve -c javax.xml.bind:jaxb-api jakarta.activation:jakarta.activation-api)
    else
        xml=$(xmvn-resolve -c jakarta.xml.bind:jakarta.xml.bind-api:4 jakarta.activation:jakarta.activation-api:2)
    fi
    descriptor=$dir/src/moditect/module-info.java
    module=$(awk '$1 == "module" {print $2}' "$descriptor")
    javac --release 11 --module-version %{version} --module-path "$jackson:$xml" \
        --patch-module "$module=$dir/target/classes" \
        -d "$dir/target/module-info/META-INF/versions/11" "$descriptor"
    echo 'Multi-Release: true' > "$dir/target/module-info.mf"
    jar --update --file "$dir"/target/*-%{version}.jar --manifest "$dir/target/module-info.mf" \
        -C "$dir/target/module-info" META-INF/versions/11/module-info.class
done

%files -f .mfiles
%doc README.md
%license LICENSE

%files -n jackson-module-jaxb-annotations -f .mfiles-jaxb
%license LICENSE jaxb/src/main/resources/META-INF/NOTICE

%files -n jackson-module-jakarta-xmlbind-annotations -f .mfiles-jakarta
%license LICENSE

%files -n jackson-module-guice -f .mfiles-guice
%license LICENSE

%changelog
%autochangelog
