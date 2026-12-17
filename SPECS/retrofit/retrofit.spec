# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           retrofit
Version:        2.5.0
Release:        %autorelease
Summary:        Type-safe HTTP client with support for Moshi
License:        Apache-2.0
URL:            https://github.com/square/retrofit
VCS:            git:https://github.com/square/retrofit.git
#!RemoteAsset:  sha256:034408e91c07e4468e0e659ceb36f555e7b44cf35f1f907e556f285eb51c974d
Source0:        https://codeload.github.com/square/retrofit/tar.gz/refs/tags/parent-%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Only the compiler is run from the release archive.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.squareup.moshi:moshi)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Retrofit converts a Java or Kotlin interface into an HTTP client using
OkHttp. This package includes the Moshi JSON converter.

%prep
%autosetup -n %{name}-parent-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif
# The Android selector needs the Android SDK. Use the Java platform
# selector supplied by Retrofit for JVM installations.
platform=retrofit/src/main/java/retrofit2/Platform.java
sed -i -e '/^import android\./d' \
    -e '/^  private static Platform findPlatform()/,/^  }$/c\  private static Platform findPlatform() { return new Java8(); }' \
    -e '/^  static class Android extends Platform {/,/^  }$/d' "$platform"

%build
%if %{with bootstrap}
compiler=(java -Xmx3600m -XX:ActiveProcessorCount=4 -cp "$PWD/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
classpath=$(xmvn-resolve org.jetbrains.kotlin:kotlin-stdlib)
for artifact in \
    com.google.code.findbugs:jsr305 \
    com.squareup.moshi:moshi \
    com.squareup.okhttp3:okhttp \
    com.squareup.okio:okio \
    org.codehaus.mojo:animal-sniffer-annotations; do
    classpath="$classpath:$(xmvn-resolve "$artifact")"
done
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -Dtype=pom retrofit-converters/pom.xml
for part in retrofit retrofit-converters/moshi; do
    mkdir -p "$part/classes"
    find "$part/src/main/java" -name '*.java' | sort > java.sources
    javac --release 8 -cp "$classpath" -d "$part/classes" @java.sources
    if [ "$part" = retrofit ]; then
        "${compiler[@]}" -no-stdlib -no-reflect -cp "$part/classes:$classpath" \
            -jvm-target 1.8 -d "$part/classes" "$part/src/main/java/retrofit2/KotlinExtensions.kt"
    fi
    if [ -d "$part/src/main/resources" ]; then
        cp -a "$part/src/main/resources/." "$part/classes/"
    fi
    jar cf "$part.jar" -C "$part/classes" .
    %mvn_artifact "$part/pom.xml" "$part.jar"
    classpath="$classpath:$part.jar"
done

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
