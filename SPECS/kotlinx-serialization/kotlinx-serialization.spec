# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kotlinx-serialization
Version:        1.13.0
Release:        %autorelease
Summary:        Multiplatform serialization formats for the Kotlin JVM
License:        Apache-2.0
URL:            https://github.com/Kotlin/kotlinx.serialization
VCS:            git:https://github.com/Kotlin/kotlinx.serialization.git
#!RemoteAsset:  sha256:5544ec10e57cb22866b935aa9b351ee1460735e62c3334c43cc3ae5e7a92cf3e
Source0:        https://codeload.github.com/Kotlin/kotlinx.serialization/tar.gz/refs/tags/v%{version}#/kotlinx.serialization-v%{version}.tar.gz
#!RemoteAsset:  sha256:4f8e55ba312f3ea93723e2337a3f2c3b2d27a66e715d225fa1ed5520f2f0bed0
Source1:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-bom/%{version}/kotlinx-serialization-bom-%{version}.pom
#!RemoteAsset:  sha256:2145edca7a506739e416622a87e886499ac7ee02af913382968643e4a47be059
Source2:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-core-jvm/%{version}/kotlinx-serialization-core-jvm-%{version}.pom
#!RemoteAsset:  sha256:cb769e5c57727986cbe30042ba3496dea24a120e61909e43dea9d5f892bb590e
Source3:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-json-jvm/%{version}/kotlinx-serialization-json-jvm-%{version}.pom
#!RemoteAsset:  sha256:3ef0a06ff9ba5c95bd424a34075bf06790aed319f4ca32d488aa55142c3a05c2
Source4:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-cbor-jvm/%{version}/kotlinx-serialization-cbor-jvm-%{version}.pom
#!RemoteAsset:  sha256:5ff623d4e52ed6e775849ee22a0aedf6bad4bee3128de1b04152ac377c805f38
Source5:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-protobuf-jvm/%{version}/kotlinx-serialization-protobuf-jvm-%{version}.pom
#!RemoteAsset:  sha256:ad54077d9173abcfaf5c84e33080d079bbf627f2cda3d5e3d0e12b7c9df9614a
Source6:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-properties-jvm/%{version}/kotlinx-serialization-properties-jvm-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  kotlin-compiler
BuildRequires:  maven-local
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains:annotations)

%description
Kotlinx Serialization supplies runtime serializers for the JVM. The
distribution includes JSON, CBOR, Protocol Buffers and property maps,
along with the serialization platform BOM.

%prep
%autosetup -n kotlinx.serialization-%{version}

%build
base=$PWD
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains:annotations)
options=(
  -no-stdlib -no-reflect -jvm-target 1.8
  -opt-in=kotlin.ExperimentalMultiplatform
  -opt-in=kotlin.uuid.ExperimentalUuidApi
  -opt-in=kotlin.ExperimentalSubclassOptIn
  -opt-in=kotlinx.serialization.InternalSerializationApi
  -opt-in=kotlinx.serialization.SealedSerializationApi
  -opt-in=kotlinx.serialization.ExperimentalSerializationApi
  -Xexpect-actual-classes -Xmulti-platform
  -Xreturn-value-checker=full
)
for part in core formats/json formats/cbor formats/protobuf formats/properties; do
    pushd "$part"
    name=kotlinx-serialization-${part##*/}
    dirs=(commonMain/src)
    if [ -d jvmMain/src ]; then dirs+=(jvmMain/src); fi
    case "$part" in
        formats/json) opt=(-opt-in=kotlinx.serialization.internal.CoreFriendModuleApi
                           -opt-in=kotlinx.serialization.json.internal.JsonFriendModuleApi) ;;
        formats/protobuf) opt=(-opt-in=kotlinx.serialization.internal.CoreFriendModuleApi) ;;
        *) opt=() ;;
    esac
    find "${dirs[@]}" -name '*.kt' | sort > sources
    sed -E 's|^([^/]+).*|-Xfragment-sources=\1:&|' sources > fragments
    kotlinc -J-Xmx3g -J-XX:ActiveProcessorCount=4 "${options[@]}" "${opt[@]}" -module-name "$name" -classpath "$classpath" \
        -Xfragments=commonMain,jvmMain -Xfragment-refines=jvmMain:commonMain \
        @fragments @sources -d classes
    if [ -d jvmMain/resources ]; then cp -a jvmMain/resources/. classes/; fi
    module=${name//-/.}
    javac --release 9 --module-path "$classpath" --patch-module "$module=classes" \
        -d classes/META-INF/versions/9 jvmMainModule/src/module-info.java
    echo 'Multi-Release: true' > manifest
    jar cfm "$base/$name-jvm.jar" manifest -C classes .
    if [ "$part" = core ]; then classpath="$classpath:$base/$name-jvm.jar"; fi
    popd
done

%mvn_artifact -Dtype=pom %{SOURCE1}
%mvn_artifact %{SOURCE2} kotlinx-serialization-core-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-core-jvm org.jetbrains.kotlinx:kotlinx-serialization-core
%mvn_artifact %{SOURCE3} kotlinx-serialization-json-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-json-jvm org.jetbrains.kotlinx:kotlinx-serialization-json
%mvn_artifact %{SOURCE4} kotlinx-serialization-cbor-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm org.jetbrains.kotlinx:kotlinx-serialization-cbor
%mvn_artifact %{SOURCE5} kotlinx-serialization-protobuf-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm org.jetbrains.kotlinx:kotlinx-serialization-protobuf
%mvn_artifact %{SOURCE6} kotlinx-serialization-properties-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-properties-jvm org.jetbrains.kotlinx:kotlinx-serialization-properties

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
