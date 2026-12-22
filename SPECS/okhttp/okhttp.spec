# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.5.0

Name:           okhttp
Version:        5.5.1
Release:        %autorelease
Summary:        HTTP client for Java and Kotlin
License:        Apache-2.0
URL:            https://github.com/square/okhttp
VCS:            git:https://github.com/square/okhttp.git
#!RemoteAsset:  sha256:f51d3c5bcceb40537278d8be1d865dabe4430c097970463d96769008b5a03fc5
Source0:        https://codeload.github.com/square/okhttp/tar.gz/refs/tags/parent-%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:eed3e0c994d7588d27f74e80c5623a97118006d78ed2c5bb756af97903815a27
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:146234d3d3554709dc77e99d25dcd74c6e1dc00d9a33aa55010090b566a7bfd2
Source2:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-jvm/%{version}/okhttp-jvm-%{version}.pom
#!RemoteAsset:  sha256:53371e77791931d869936f4989a3e003712d1e9f3ed634a455f0881f4a217bd2
Source3:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-java-net-cookiejar/%{version}/okhttp-java-net-cookiejar-%{version}.pom
#!RemoteAsset:  sha256:dc9e97108c8a53552640eab887c216c4c97cbdbecb43228ef81f9c6dfdeaf282
Source4:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-urlconnection/%{version}/okhttp-urlconnection-%{version}.pom
#!RemoteAsset:  sha256:251cc3706022b60b7ab8248353ea7f3ecad1050a470d9fabbf4a58865333c55e
Source5:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/logging-interceptor/%{version}/logging-interceptor-%{version}.pom
#!RemoteAsset:  sha256:893332160ab6e17ad2057b9aa1dcb82f7bba2b9d7a3e9bf5f43916af75c81215
Source6:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-sse/%{version}/okhttp-sse-%{version}.pom
#!RemoteAsset:  sha256:6a125dd925d505d2819b9ba3bda71b8e4838458f8719357f1fb1182556756188
Source7:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-dnsoverhttps/%{version}/okhttp-dnsoverhttps-%{version}.pom
#!RemoteAsset:  sha256:85fc3a7ef2d6e2d190fa504004ef5f42d2ff85a1169b135bc7470bf552b5a2eb
Source8:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-tls/%{version}/okhttp-tls-%{version}.pom
#!RemoteAsset:  sha256:33fa26b4a476dc46e595143b0a5d247e99018e6ad41601f037c0f49f00e853dc
Source9:        https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-coroutines/%{version}/okhttp-coroutines-%{version}.pom
#!RemoteAsset:  sha256:92f38971c4d53e6c56bbbd5860aeb169984b7bbfdd5a839245ae7aceeba4d3bd
Source10:       https://maven.aliyun.com/repository/central/com/squareup/okhttp3/okhttp-bom/%{version}/okhttp-bom-%{version}.pom
# Resolve the optional OpenJSSE provider when selected.
Patch2001:      2001-load-openjsse-when-selected.patch
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.squareup.okio:okio-jvm)
BuildRequires:  mvn(com.squareup:kotlinpoet-jvm)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bctls-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
OkHttp supports HTTP/2, connection pooling, response caching and TLS.
The JVM modules include logging, DNS over HTTPS, server-sent events,
URL connections, cookie handling, TLS utilities and coroutine integration.

%prep
%autosetup -p1 -n okhttp-parent-%{version}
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
compiler+=(-no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.2 -opt-in=okhttp3.internal.OkHttpInternalApi)
cp=$(xmvn-resolve -c com.squareup.okio:okio-jvm org.jetbrains.kotlin:kotlin-stdlib org.jetbrains:annotations)
# Compile the upstream Unicode table generator before the HTTP client.
idna=okhttp-idna-mapping-table/src/main
generator="$cp:$(xmvn-resolve -c com.squareup:kotlinpoet-jvm org.jetbrains.kotlin:kotlin-reflect)"
"${compiler[@]}" -module-name idna -classpath "$generator" "$idna/kotlin" -d generator
java -cp "generator:$idna/resources:$generator" okhttp3.internal.idn.GenerateIdnaMappingTableCode generated
sed 's/\$projectVersion/%{version}/g' okhttp/src/commonJvmAndroid/kotlinTemplates/okhttp3/internal/-InternalVersion.kt \
    > generated/-InternalVersion.kt

# Compile the shared and JVM source sets together as in the upstream JVM target.
platform=$(xmvn-resolve -c org.bouncycastle:bcprov-jdk18on org.bouncycastle:bctls-jdk18on \
    org.bouncycastle:bcutil-jdk18on org.codehaus.mojo:animal-sniffer-annotations \
    org.conscrypt:conscrypt-openjdk org.graalvm.sdk:nativeimage)
find okhttp/src/commonJvmAndroid/kotlin generated -name '*.kt' | sort > common.sources
find okhttp/src/jvmMain/kotlin -name '*.kt' | sort > jvm.sources
"${compiler[@]}" -module-name okhttp -Xmulti-platform -Xexpect-actual-classes \
    -Xcommon-sources="$(paste -sd, common.sources)" -classpath "$cp:$platform" \
    @common.sources @jvm.sources -d classes
cp -a okhttp/src/jvmMain/resources/. classes/
jar --create --file okhttp-jvm.jar -C classes .
%mvn_artifact %{SOURCE2} okhttp-jvm.jar
%mvn_alias com.squareup.okhttp3:okhttp-jvm com.squareup.okhttp3:okhttp
%mvn_file com.squareup.okhttp3:okhttp-jvm %{name}/okhttp-jvm %{name}/okhttp

cp="$cp:$platform:$base/okhttp-jvm.jar:$(xmvn-resolve -c org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)"
for part in okhttp-{java-net-cookiejar,urlconnection,logging-interceptor,sse,dnsoverhttps,tls,coroutines}; do
    "${compiler[@]}" -module-name "$part" -Xfriend-paths="$base/okhttp-jvm.jar" \
        -classpath "$cp" "$part/src/main/kotlin" -d "$part.jar"
    cp="$cp:$base/$part.jar"
done
%mvn_artifact %{SOURCE3} okhttp-java-net-cookiejar.jar
%mvn_artifact %{SOURCE4} okhttp-urlconnection.jar
%mvn_artifact %{SOURCE5} okhttp-logging-interceptor.jar
%mvn_artifact %{SOURCE6} okhttp-sse.jar
%mvn_artifact %{SOURCE7} okhttp-dnsoverhttps.jar
%mvn_artifact %{SOURCE8} okhttp-tls.jar
%mvn_artifact %{SOURCE9} okhttp-coroutines.jar
%mvn_artifact -Dtype=pom %{SOURCE10}

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
