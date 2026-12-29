# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hppc
Version:        0.13.0
Release:        %autorelease
Summary:        High performance collections for Java primitives
License:        Apache-2.0
URL:            https://github.com/carrotsearch/hppc
VCS:            git:https://github.com/carrotsearch/hppc.git
#!RemoteAsset:  sha256:d5526ed9e84d89dd447a87cbe7359b4d108a552c12df1f4996e20453a252a1af
Source0:        https://codeload.github.com/carrotsearch/hppc/tar.gz/refs/tags/%{version}#/hppc-%{version}.tar.gz
#!RemoteAsset:  sha256:98478c29e2b01383577257f2dd1ce0b56ee632701b9053ac713717ca6dfdd447
Source1:        https://maven.aliyun.com/repository/central/com/carrotsearch/hppc/%{version}/hppc-%{version}.pom
# Keep the template generator independent of the Gradle console launcher.
Patch0:         2000-standalone-template-processor.patch
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.antlr:antlr4)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
HPPC provides Java collections for primitive values and objects. It generates
type-specific lists, sets, maps, stacks and deques from templates to avoid
boxing primitive values.

%prep
%autosetup -p1
cp -p %{SOURCE1} pom.xml

%build
# The Gradle build generates the collection specializations in two steps.
mkdir genparser tools generated classes
antlr4 -visitor -package com.carrotsearch.hppc.generator.parser \
    -Xexact-output-dir -o genparser \
    hppc-template-processor/src/main/antlr/com/carrotsearch/hppc/generator/parser/Java{Lexer,Parser}.g4
cp=$(build-classpath antlr4/antlr4-complete)
for dep in org.apache.velocity:velocity-engine-core org.apache.commons:commons-lang3 org.slf4j:slf4j-api; do
    cp="$cp:$(xmvn-resolve "$dep")"
done
find genparser hppc-template-{intrinsics,processor}/src/main/java -name '*.java' | sort > tool-sources
javac -encoding UTF-8 -cp "$cp" -d tools @tool-sources
java -cp "tools:$cp" com.carrotsearch.hppc.generator.TemplateProcessor hppc/src/main/templates generated

release=$(awk -F '"' '/^minJava =/ { print $2 }' gradle/libs.versions.toml)
find generated hppc/src/main/java -name '*.java' | sort > sources
javac -encoding UTF-8 --release "$release" -d classes @sources
jar --create --file %{name}.jar -C classes .
%mvn_artifact pom.xml %{name}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md CHANGES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
