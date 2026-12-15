# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-dataformats-text
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson data binding for CSV, Java properties, TOML and YAML
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://github.com/FasterXML/jackson-dataformats-text
VCS:            git:https://github.com/FasterXML/jackson-dataformats-text.git
#!RemoteAsset:  sha256:a6121d63d63be9a36fe6260a2c91fe5e98b1bcbc408b9f0b1698460b8f509311
Source0:        https://codeload.github.com/FasterXML/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
# Provide scanner state in the TOML skeleton for JFlex 1.7.
Patch2000:      2000-adapt-toml-skeleton-to-system-jflex.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(de.jflex:jflex-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Jackson parsers, generators and data binding modules for CSV, Java
properties, TOML and YAML documents.

%prep
%autosetup -p1 -n %{name}-%{name}-%{version}
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin
cp -p toml/LICENSE LICENSE.toml

%build -a
# Compile the upstream JPMS descriptors with the distribution JDK.
modules=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind org.yaml:snakeyaml)
for dir in csv properties toml yaml; do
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
%license LICENSE LICENSE.toml

%changelog
%autochangelog
