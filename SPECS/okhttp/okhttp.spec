# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           okhttp
Version:        3.14.9
Release:        %autorelease
Summary:        HTTP and HTTP/2 client for the Java platform
License:        Apache-2.0
URL:            https://github.com/square/okhttp
VCS:            git:https://github.com/square/okhttp.git
#!RemoteAsset:  sha256:f2193d0882f99fc75234eed6db09e7e1c9cffa5305eae885f4503e8767d6594d
Source0:        https://codeload.github.com/square/okhttp/tar.gz/refs/tags/parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
OkHttp provides pooled connections, transparent compression, response
caching and TLS for HTTP clients. This package includes the logging
interceptor, URLConnection bridge, DNS over HTTPS, TLS and SSE helpers.

%prep
%autosetup -n okhttp-parent-%{version}
# openRuyi uses the upstream JVM platform selector. The Android selector
# depends on the Dalvik runtime and the Android platform SDK.
platform=okhttp/src/main/java/okhttp3/internal/platform
sed -i -e '/^  private static Platform findAndroidPlatform()/,/^  }/d' \
       -e '/^    if (isAndroid()) {$/,/^    }$/c\\    return findJvmPlatform();' \
       "$platform/Platform.java"
sed 's/${project.version}/%{version}/' okhttp/src/main/java-templates/okhttp3/internal/Version.java \
    > okhttp/src/main/java/okhttp3/internal/Version.java
%pom_change_dep org.conscrypt:conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk . okhttp
%pom_change_dep org.bouncycastle:bcprov-jdk15on org.bouncycastle:bcprov-jdk18on . okhttp-tls

%build
classpath=$(build-classpath okio/okio jsr305/jsr305 animal-sniffer/animal-sniffer-annotations \
    bcprov):%{_prefix}/lib/java/conscrypt/conscrypt-openjdk.jar
%mvn_artifact -Dtype=pom pom.xml
for module in okhttp okhttp-{logging-interceptor,urlconnection,sse,dnsoverhttps,tls}; do
    mkdir -p "$module/classes"
    find "$module/src/main/java" -name '*.java' \
        ! -name AndroidPlatform.java ! -name Android10Platform.java | sort > sources
    javac -encoding UTF-8 --release 8 -cp "$classpath" -d "$module/classes" @sources
    if [ -d "$module/src/main/resources" ]; then
        cp -a "$module/src/main/resources/." "$module/classes/"
    fi
    jar --create --file "$module.jar" -C "$module/classes" .
    %mvn_artifact "$module/pom.xml" "$module.jar"
    classpath="$classpath:$module.jar"
done

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
