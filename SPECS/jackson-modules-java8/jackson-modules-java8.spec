# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-modules-java8
Version:        2.23.1
Release:        %autorelease
Summary:        Jackson data binding for Java 8 types and parameter names
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-modules-java8
VCS:            git:https://github.com/FasterXML/jackson-modules-java8.git
#!RemoteAsset:  sha256:f6b862033a2d3146500af547788a4411ae4669b4374776db232835b35a9c51d4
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
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
Jackson modules for Java optional values, date and time types and
constructor parameter names.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :moditect-maven-plugin

# The distribution parent keeps the version property without activating the plugin.
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" \
    '<version>${version.plugin.enforcer}</version>' datetime parameter-names

%build -a
# Compile the upstream JPMS descriptors with the distribution JDK.
modules=$(xmvn-resolve -c com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core com.fasterxml.jackson.core:jackson-databind)
for dir in datatypes datetime parameter-names; do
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
%license LICENSE

%changelog
%autochangelog
