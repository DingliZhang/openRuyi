# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-module-kotlin
Version:        2.23.1
Release:        %autorelease
Summary:        Kotlin support for Jackson data binding
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-module-kotlin
VCS:            git:https://github.com/FasterXML/jackson-module-kotlin.git
#!RemoteAsset:  sha256:15cbc4d4c11a971865fa4a89ea1876d42564d460603b5bb85423287584196fbe
Source0:        https://codeload.github.com/FasterXML/jackson-module-kotlin/tar.gz/refs/tags/jackson-module-kotlin-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:a98e05b72ab61ccc996f059650c2ac4cd5b75d5b2f636edb0852a22c8b5ab7ae
Source1:        https://maven.aliyun.com/repository/central/com/fasterxml/jackson/module/jackson-module-kotlin/%{version}/jackson-module-kotlin-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  kotlin-compiler
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires:  mvn(org.jetbrains:annotations)

%description
The Jackson Kotlin module lets the data binding API discover Kotlin
constructors, default values and nullability through Kotlin reflection.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Generate the same version provider as the Jackson Maven parent.
dir=src/main/java/com/fasterxml/jackson/module/kotlin
sed -e 's/@package@/com.fasterxml.jackson.module.kotlin/g' \
    -e 's/@projectversion@/%{version}/g' \
    -e 's/@projectgroupid@/com.fasterxml.jackson.module/g' \
    -e 's/@projectartifactid@/%{name}/g' \
    "$dir/PackageVersion.java.in" > "$dir/PackageVersion.java"

%build
classpath=$(xmvn-resolve org.jetbrains.kotlin:kotlin-stdlib)
classpath="$classpath:$(xmvn-resolve org.jetbrains:annotations)"
for artifact in \
    com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core \
    com.fasterxml.jackson.core:jackson-databind \
    org.jetbrains.kotlin:kotlin-reflect \
    org.jetbrains.kotlin:kotlin-stdlib-jdk8; do
    classpath="$classpath:$(xmvn-resolve "$artifact")"
done
mkdir classes
find src/main/java -name '*.java' | sort > java.sources
kotlinc -J-Xmx3600m -J-XX:ActiveProcessorCount=4 -no-stdlib -no-reflect -cp "$classpath" -jvm-target 1.8 \
    -module-name jackson-module-kotlin -d classes src/main/kotlin @java.sources
javac --release 8 -cp "classes:$classpath" -d classes @java.sources
jar cf %{name}.jar -C classes . -C src/main/resources .
%mvn_artifact %{SOURCE1} %{name}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
