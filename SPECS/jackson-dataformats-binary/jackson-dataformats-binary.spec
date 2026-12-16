# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-dataformats-binary
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson streaming and data binding for Smile and CBOR
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-dataformats-binary
VCS:            git:https://github.com/FasterXML/jackson-dataformats-binary.git
#!RemoteAsset:  sha256:3df71374d78d9b98e34023833348d6cbed063cd978408a2891bbb9b8e5056386
Source0:        https://codeload.github.com/FasterXML/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -pl
BuildOption(build):  cbor,smile
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Jackson parsers and generators for the Smile and CBOR binary formats.

%prep
%autosetup -n %{name}-%{name}-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin smile

%build -a
modules=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind)
for dir in cbor smile; do
    descriptor=$dir/src/moditect/module-info.java
    module=$(awk '$1 == "module" {print $2}' "$descriptor")
    javac --release 9 --module-version %{version} --module-path "$modules" \
        --patch-module "$module=$dir/target/classes" \
        -d "$dir/target/module-info/META-INF/versions/9" "$descriptor"
    echo 'Multi-Release: true' > "$dir/target/module-info.mf"
    jar --update --file "$dir"/target/*-%{version}.jar --manifest "$dir/target/module-info.mf" \
        -C "$dir/target/module-info" META-INF/versions/9/module-info.class
done

%files -f .mfiles
%doc README.md
%license LICENSE cbor/src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
