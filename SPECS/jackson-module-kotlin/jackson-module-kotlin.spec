# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           jackson-module-kotlin
Version:        2.21.2
Release:        %autorelease
Summary:        Kotlin support for Jackson data binding
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-module-kotlin
VCS:            git:https://github.com/FasterXML/jackson-module-kotlin.git
#!RemoteAsset:  sha256:9418d8768d02c47967e5cda72ee5cca2635aa827f2fb15d2c4dee132fe5c604b
Source0:        https://codeload.github.com/FasterXML/jackson-module-kotlin/tar.gz/refs/tags/jackson-module-kotlin-%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Only the compiler is run from the release archive.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:0a52ea1742c6be8bc9a538cca1193fddfe76dea4e39c29d99945db8f9c5841f7
Source2:        https://maven.aliyun.com/repository/central/com/fasterxml/jackson/module/jackson-module-kotlin/%{version}/jackson-module-kotlin-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
The Jackson Kotlin module lets the data binding API discover Kotlin
constructors, default values and nullability through Kotlin reflection.

%prep
%autosetup -n %{name}-%{name}-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif
# Generate the same version provider as the Jackson Maven parent.
dir=src/main/java/com/fasterxml/jackson/module/kotlin
sed -e 's/@package@/com.fasterxml.jackson.module.kotlin/g' \
    -e 's/@projectversion@/%{version}/g' \
    -e 's/@projectgroupid@/com.fasterxml.jackson.module/g' \
    -e 's/@projectartifactid@/%{name}/g' \
    "$dir/PackageVersion.java.in" > "$dir/PackageVersion.java"

%build
%if %{with bootstrap}
compiler=(java -Xmx3600m -XX:ActiveProcessorCount=4 -cp "$PWD/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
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
"${compiler[@]}" -no-stdlib -no-reflect -cp "$classpath" -jvm-target 1.8 \
    -module-name jackson-module-kotlin -d classes src/main/kotlin @java.sources
javac --release 8 -cp "classes:$classpath" -d classes @java.sources
jar cf %{name}.jar -C classes . -C src/main/resources .
%mvn_artifact %{SOURCE2} %{name}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
