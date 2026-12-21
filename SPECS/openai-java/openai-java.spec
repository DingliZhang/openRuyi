# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           openai-java
Version:        5.10.0
Release:        %autorelease
Summary:        OpenAI API client library for Java
License:        Apache-2.0
URL:            https://github.com/openai/openai-java
VCS:            git:https://github.com/openai/openai-java.git
#!RemoteAsset:  sha256:9af776f4315a92f17f3277d0abfc455ab2c9c9c599ed442e1c79054a38667643
Source0:        https://codeload.github.com/openai/openai-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Only the compiler is run from the release archive.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:d1a0795664f0273cc45d1a090a0c2d4fcc124eda006c8b5b9b5efd2bca8d5eba
Source2:        https://maven.aliyun.com/repository/central/com/openai/openai-java-core/%{version}/openai-java-core-%{version}.pom
#!RemoteAsset:  sha256:ce1096a705531366e3cccc36e4032ee7c55db7510b741f05ac5e2e342bf1b249
Source3:        https://maven.aliyun.com/repository/central/com/openai/openai-java-client-okhttp/%{version}/openai-java-client-okhttp-%{version}.pom
#!RemoteAsset:  sha256:f5ce3333fbb26d7b00e1bb64c0071fc7379920d0989f80f1761e956cc70853fb
Source4:        https://maven.aliyun.com/repository/central/com/openai/openai-java/%{version}/openai-java-%{version}.pom
#!RemoteAsset:  sha256:e492972c6047385c9a120039c3e0fb38c4d16e9ffd77ab11d799f1ae7ac79b6f
Source5:        https://maven.aliyun.com/repository/central/com/openai/openai-java-runtime/%{version}/openai-java-runtime-%{version}.pom
#!RemoteAsset:  sha256:e5852e799fee6ace5371c95c287f56dd2f912be3f15d3b04c338b85685796478
Source6:        https://maven.aliyun.com/repository/central/com/openai/openai-java-http-okhttp/%{version}/openai-java-http-okhttp-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-kotlin)
BuildRequires:  mvn(com.github.victools:jsonschema-generator)
BuildRequires:  mvn(com.github.victools:jsonschema-module-jackson)
BuildRequires:  mvn(com.github.victools:jsonschema-module-swagger-2)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp-jvm)
BuildRequires:  mvn(com.squareup.okio:okio-jvm)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
The OpenAI Java library provides synchronous and asynchronous clients,
typed API requests and streaming responses with an OkHttp transport.

%prep
%autosetup
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif
# Match CoreDistribution.owner so that Responses can use its own
# runtime without the full set of generated models.
src=openai-java-core/src/main/kotlin/com/openai
sed -i 's|null /\* SDK_PACKAGE_VERSION \*/|"%{version}"|' "$src/core/Properties.kt"
find "$src" -name '*.kt' | sort > canonical.sources
grep -E '/com/openai/(models/[^/]+[.]kt$|models/responses/|core/|auth/|azure/|credential/|errors/|responses/|services/(blocking|async)/responses/)' \
    canonical.sources > runtime.sources
grep -Fvx -f runtime.sources canonical.sources > core.sources
find openai-java-runtime/src/main/kotlin -name '*.kt' | sort >> runtime.sources

%build
%if %{with bootstrap}
compiler=(java -Xmx5500m -XX:ActiveProcessorCount=4 -cp "$PWD/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
compiler+=(-no-stdlib -no-reflect -Xjdk-release=8 -jvm-default=no-compatibility
           -language-version 2.0 -api-version 2.0)
cp=$(xmvn-resolve -c \
    com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core \
    com.fasterxml.jackson.core:jackson-databind \
    com.fasterxml.jackson.datatype:jackson-datatype-jdk8 \
    com.fasterxml.jackson.datatype:jackson-datatype-jsr310 \
    com.fasterxml.jackson.module:jackson-module-kotlin \
    com.github.victools:jsonschema-generator \
    com.github.victools:jsonschema-module-jackson \
    com.github.victools:jsonschema-module-swagger-2 \
    com.google.errorprone:error_prone_annotations \
    com.squareup.okhttp3:okhttp-jvm \
    com.squareup.okio:okio-jvm \
    io.swagger.core.v3:swagger-annotations \
    org.jetbrains.kotlin:kotlin-reflect \
    org.jetbrains.kotlin:kotlin-stdlib \
    org.jetbrains.kotlin:kotlin-stdlib-jdk8)
friends=
for part in runtime core http-okhttp client-okhttp; do
    module=openai-java-$part
    case "$part" in
        core|runtime) sources="@$part.sources" ;;
        *) sources="$module/src/main/kotlin" ;;
    esac
    "${compiler[@]}" -module-name "$module" -cp "$cp" ${friends:+-Xfriend-paths="$friends"} \
        -d "$module/classes" "$sources"
    if [ -d "$module/src/main/resources" ]; then
        cp -a "$module/src/main/resources/." "$module/classes/"
    fi
    jar cf "$module.jar" -C "$module/classes" .
    cp="$cp:$PWD/$module.jar"
    friends="${friends:+$friends,}$PWD/$module.jar"
done

%mvn_artifact %{SOURCE5} openai-java-runtime.jar
%mvn_artifact %{SOURCE6} openai-java-http-okhttp.jar
# The umbrella module is a manifest and a POM that pulls in the client.
mkdir manifest
jar cf openai-java.jar -C manifest .
%mvn_artifact %{SOURCE2} openai-java-core.jar
%mvn_artifact %{SOURCE3} openai-java-client-okhttp.jar
%mvn_artifact %{SOURCE4} openai-java.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
