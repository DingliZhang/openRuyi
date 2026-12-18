# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           kotlinx-serialization
Version:        1.11.0
Release:        %autorelease
Summary:        Multiplatform serialization formats for the Kotlin JVM
License:        Apache-2.0
URL:            https://github.com/Kotlin/kotlinx.serialization
VCS:            git:https://github.com/Kotlin/kotlinx.serialization.git
#!RemoteAsset:  sha256:02fdc43669858e91a07b9a103ce7f846ef51847626ea85ca6c971a37439100ad
Source0:        https://codeload.github.com/Kotlin/kotlinx.serialization/tar.gz/refs/tags/v%{version}#/kotlinx.serialization-v%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:3be221b6da86dcda51cac6c4b2404b89e95ab09cc8d06a05689be2ef36735dec
Source2:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-bom/%{version}/kotlinx-serialization-bom-%{version}.pom
#!RemoteAsset:  sha256:83039385976fdc494241f4572558a136e7b21116d7279b26daf335478bfacb57
Source3:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-core-jvm/%{version}/kotlinx-serialization-core-jvm-%{version}.pom
#!RemoteAsset:  sha256:dc6ffce390f328d9bca740a63b91092afd09f4473a1f2a80d77d64b3c5b505d3
Source4:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-json-jvm/%{version}/kotlinx-serialization-json-jvm-%{version}.pom
#!RemoteAsset:  sha256:4d7a06e54d9df5bc0707117e9312a7a53b7541721832f79918da75fae0a38991
Source5:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-cbor-jvm/%{version}/kotlinx-serialization-cbor-jvm-%{version}.pom
#!RemoteAsset:  sha256:e2f74b9b7067ef7f91e5c5afb7657ea9a951692f7dbd0b10c8de14175ec3b66a
Source6:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-protobuf-jvm/%{version}/kotlinx-serialization-protobuf-jvm-%{version}.pom
#!RemoteAsset:  sha256:8a890c659333e8f02e176fc86addd887df0d3e800ae4d88f27574a1b26e81772
Source7:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-serialization-properties-jvm/%{version}/kotlinx-serialization-properties-jvm-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Kotlinx Serialization supplies runtime serializers for the JVM. The
distribution includes JSON, CBOR, Protocol Buffers and property maps,
along with the serialization platform BOM.

%prep
%autosetup -n kotlinx.serialization-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif
# The packaged Kotlin compiler predates unnamed local variables. Keep
# the class availability probe, which is evaluated for its side effect.
sed -i 's/val _ = Class.forName/Class.forName/' core/jvmMain/src/kotlinx/serialization/internal/Caching.kt

%build
base=$PWD
%if %{with bootstrap}
compiler=(java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains:annotations)
options=(
  -no-stdlib -no-reflect -jvm-target 1.8
  -opt-in=kotlin.ExperimentalMultiplatform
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
    "${compiler[@]}" "${options[@]}" "${opt[@]}" -module-name "$name" -classpath "$classpath" \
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

%mvn_artifact -Dtype=pom %{SOURCE2}
%mvn_artifact %{SOURCE3} kotlinx-serialization-core-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-core-jvm org.jetbrains.kotlinx:kotlinx-serialization-core
%mvn_artifact %{SOURCE4} kotlinx-serialization-json-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-json-jvm org.jetbrains.kotlinx:kotlinx-serialization-json
%mvn_artifact %{SOURCE5} kotlinx-serialization-cbor-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm org.jetbrains.kotlinx:kotlinx-serialization-cbor
%mvn_artifact %{SOURCE6} kotlinx-serialization-protobuf-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm org.jetbrains.kotlinx:kotlinx-serialization-protobuf
%mvn_artifact %{SOURCE7} kotlinx-serialization-properties-jvm.jar
%mvn_alias org.jetbrains.kotlinx:kotlinx-serialization-properties-jvm org.jetbrains.kotlinx:kotlinx-serialization-properties

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
