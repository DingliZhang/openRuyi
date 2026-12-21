# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.5.0

Name:           moshi
Version:        1.15.2
Release:        %autorelease
Summary:        JSON library for Java and Kotlin
License:        Apache-2.0
URL:            https://github.com/square/moshi
VCS:            git:https://github.com/square/moshi.git
#!RemoteAsset:  sha256:2d2413f6245ae3dcb1ce16101f2edb432b4fa98e72b9532efb9ed54f1d70b5fd
Source0:        https://codeload.github.com/square/moshi/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:eed3e0c994d7588d27f74e80c5623a97118006d78ed2c5bb756af97903815a27
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:317a1d3fb7054031bfe90cca89b1024901fd9b9fcca99166c2ce7853b5fc7bd9
Source2:        https://maven.aliyun.com/repository/central/com/squareup/moshi/moshi/%{version}/moshi-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.squareup.okio:okio-jvm)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Moshi maps JSON to Java objects. It includes streaming readers and writers,
Kotlin extensions and support for Java records.

%prep
%autosetup -n moshi-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif

%build
base=$PWD
%if %{with bootstrap}
compiler=(java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
compiler+=(-no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.2)
classpath=$(xmvn-resolve -c com.squareup.okio:okio-jvm com.google.code.findbugs:jsr305 \
    org.jetbrains.kotlin:kotlin-stdlib org.jetbrains.kotlin:kotlin-stdlib-jdk8 org.jetbrains:annotations)
src=moshi/src/main
mkdir -p classes/META-INF/versions/16
find "$src/java" -name '*.java' | sort > java.sources
javac --release 8 -encoding UTF-8 -classpath "$classpath" -d classes @java.sources
"${compiler[@]}" -module-name moshi -classpath "classes:$classpath" "$src/java" -d classes
# Moshi uses a versioned adapter for record types on Java 16 and later.
javac --release 16 -classpath "classes:$classpath" -d classes/META-INF/versions/16 \
    "$src/java16/com/squareup/moshi/RecordJsonAdapter.java"
cp -a "$src/resources/." classes/
echo 'Multi-Release: true' > manifest
jar --create --file moshi.jar --manifest manifest -C classes .
%mvn_artifact %{SOURCE2} moshi.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
