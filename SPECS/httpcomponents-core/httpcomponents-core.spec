# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           httpcomponents-core
Version:        4.4.16
Release:        %autorelease
Summary:        Low-level HTTP implementation for Java
License:        Apache-2.0
URL:            https://hc.apache.org/httpcomponents-core-4.4.x/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:c1b94c37071626a39f38305aa95f31f18a7374501ebcae2a0eb75339bddb6bd8
Source0:        %{fedora_source}/httpcomponents-core.tar.zst/sha512/84d9f8c6f9da566bd73e6c2d1349ac359d4f9baaee29664a2ca383189441055540df762af02000f5a89100a7c9ae175618c68980646efb251ff378a6fed55237/httpcomponents-core.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
Low-level HTTP implementation for Java.

%prep
%autosetup -n downstream/httpcomponents-core -p1

%pom_disable_module httpcore-ab
%pom_disable_module httpcore-osgi
# Test the NIO transport with the JDK SSL provider.
%pom_remove_dep org.conscrypt:conscrypt-openjdk-uber httpcore-nio
find httpcore-nio/src/test/java -type f -name '*.java' \
    -exec grep -q 'org\.conscrypt\.' {} \; -delete

%pom_remove_plugin -r :maven-javadoc-plugin

# The legacy tests rely on Mockito 1 internals. Keep the other HTTP tests.
sed -i '/public void \(testAwaitInputInBuffer\|testAwaitInputInSocket\|testNotStaleWhenHasData\)(/i\    @org.junit.Ignore("Requires the Mockito 1 socket mock")' \
    httpcore/src/test/java/org/apache/http/impl/TestBHttpConnectionBase.java
sed -i '/public void testWriteSmallFragment\(NoBuffering\|Buffering\)(/i\    @org.junit.Ignore("Requires the Mockito 1 stream spy")' \
    httpcore/src/test/java/org/apache/http/impl/io/TestSessionInOutBuffers.java
sed -i '/public void testRequestTargetHostFallback(/i\    @org.junit.Ignore("Requires the Mockito 1 InetAddress mock")' \
    httpcore/src/test/java/org/apache/http/protocol/TestStandardInterceptors.java

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
