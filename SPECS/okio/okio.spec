# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           okio
Version:        3.18.2
Release:        %autorelease
Summary:        Byte and character I/O library for Java and Kotlin
License:        Apache-2.0
URL:            https://github.com/square/okio
VCS:            git:https://github.com/square/okio.git
#!RemoteAsset:  sha256:d327ed5e1074a7f9ddd2bc5e4230040164aa4a4c916e033d2a2ba66bd19023b9
Source0:        https://codeload.github.com/square/okio/tar.gz/refs/tags/parent-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:94ef678c6c26f04c380a902951174f216bbae4d3f1bfc421e1830f9aac556d28
Source1:        https://maven.aliyun.com/repository/central/com/squareup/okio/okio-jvm/%{version}/okio-jvm-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  kotlin-compiler
BuildRequires:  maven-local
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains:annotations)

%description
Okio provides buffered sources, sinks and immutable byte strings for Java
and Kotlin streams, files, sockets and HTTP clients.

%prep
%autosetup -n okio-parent-%{version}

%build
base=$PWD
compiler=(kotlinc -J-Xmx3g -J-XX:ActiveProcessorCount=4
          -no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.2)
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains:annotations)
pushd okio
find src/{commonMain,nonJsMain,systemFileSystemMain,zlibMain,jvmMain}/kotlin -name '*.kt' | sort > sources
sed -E 's|^src/([^/]+).*|-Xfragment-sources=\1:&|' sources > fragments
# nonJsMain supplies actual implementations used by all non-JS targets.
for part in nonJsMain systemFileSystemMain zlibMain; do
    echo "-Xfragment-refines=$part:commonMain" >> fragments
    echo "-Xfragment-refines=jvmMain:$part" >> fragments
done
"${compiler[@]}" -module-name okio -Xmulti-platform -Xexpect-actual-classes \
    -opt-in=kotlin.contracts.ExperimentalContracts -opt-in=kotlin.time.ExperimentalTime \
    -Xfragments=commonMain,nonJsMain,systemFileSystemMain,zlibMain,jvmMain \
    -classpath "$classpath" @fragments @sources -d "$base/okio-jvm.jar"
popd
%mvn_artifact %{SOURCE1} okio-jvm.jar
%mvn_alias com.squareup.okio:okio-jvm com.squareup.okio:okio
# Both JVM coordinate forms are used by existing application class paths.
%mvn_file com.squareup.okio:okio-jvm %{name}/okio-jvm %{name}/okio

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
