# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           openai-java
Version:        1.6.1
Release:        %autorelease
Summary:        OpenAI API client library for Java
License:        Apache-2.0
URL:            https://github.com/openai/openai-java
VCS:            git:https://github.com/openai/openai-java.git
#!RemoteAsset:  sha256:73f28324a0dcc3578d661b7949296f0e3575a0e0d12310b75e1a284e7dab3276
Source0:        https://codeload.github.com/openai/openai-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Only the compiler is run from the release archive.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:3f8c6affafa430aee898cd12cc69c39229ae1234e0b2d29e92790c0f2e0af9d3
Source2:        https://maven.aliyun.com/repository/central/com/openai/openai-java-core/%{version}/openai-java-core-%{version}.pom
#!RemoteAsset:  sha256:39ca7b879cad9f004f70b05b6ed38598ebebef8d435b46af324f0d4667c04f30
Source3:        https://maven.aliyun.com/repository/central/com/openai/openai-java-client-okhttp/%{version}/openai-java-client-okhttp-%{version}.pom
#!RemoteAsset:  sha256:d67e04c85848c0b752cdf4aa6e2fb8d05aaa5bd393bf7f08fa48a3ba31e9173d
Source4:        https://maven.aliyun.com/repository/central/com/openai/openai-java/%{version}/openai-java-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-kotlin)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.squareup.okhttp3:logging-interceptor)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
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
# Bind the Kotlin client to the Java accessors in the system OkHttp API.
sed -i -e '/^import okhttp3\..*\.Companion\./d' \
    -e 's/dispatcher.executorService.shutdown()/dispatcher().executorService().shutdown()/' \
    -e 's/okHttpClient.connectionPool\./okHttpClient.connectionPool()./' \
    -e 's/okHttpClient.cache?/okHttpClient.cache()?/' \
    -e 's/client.readTimeoutMillis/client.readTimeoutMillis()/g' \
    -e 's/client.callTimeoutMillis/client.callTimeoutMillis()/g' \
    -e 's/"".toRequestBody()/RequestBody.create(null, "")/' \
    -e 's/contentType()?.toMediaType()/contentType()?.let { MediaType.get(it) }/' \
    -e 's/val headers = headers.toHeaders()/val headers = headers().toHeaders()/' \
    -e 's/statusCode(): Int = code$/statusCode(): Int = code()/' \
    -e 's/body!!/this@toResponse.body()!!/g' \
    -e 's/forEach { (name, value) -> headersBuilder.put(name, value) }/for (i in 0 until size()) headersBuilder.put(name(i), value(i))/' \
    -e 's/baseUrl.toHttpUrl()/HttpUrl.get(baseUrl)/' \
    openai-java-client-okhttp/src/main/kotlin/com/openai/client/okhttp/OkHttpClient.kt

%build
%if %{with bootstrap}
compiler=(java -Xmx3600m -XX:ActiveProcessorCount=4 -cp "$PWD/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
classpath=$(xmvn-resolve org.jetbrains.kotlin:kotlin-stdlib)
for artifact in \
    com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core \
    com.fasterxml.jackson.core:jackson-databind \
    com.fasterxml.jackson.datatype:jackson-datatype-jdk8 \
    com.fasterxml.jackson.datatype:jackson-datatype-jsr310 \
    com.fasterxml.jackson.module:jackson-module-kotlin \
    com.google.errorprone:error_prone_annotations \
    com.squareup.okhttp3:logging-interceptor \
    com.squareup.okhttp3:okhttp \
    com.squareup.okio:okio \
    org.apache.httpcomponents.client5:httpclient5 \
    org.apache.httpcomponents.core5:httpcore5 \
    org.jetbrains.kotlin:kotlin-reflect \
    org.jetbrains.kotlin:kotlin-stdlib-jdk8; do
    classpath="$classpath:$(xmvn-resolve "$artifact")"
done
for module in openai-java-core openai-java-client-okhttp; do
    "${compiler[@]}" -no-stdlib -no-reflect -Xjdk-release=8 -jvm-default=no-compatibility \
        -module-name "$module" -cp "$classpath" -d "$module/classes" "$module/src/main/kotlin"
    jar cf "$module.jar" -C "$module/classes" .
    classpath="$classpath:$module.jar"
done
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
