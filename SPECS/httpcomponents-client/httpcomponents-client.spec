# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           httpcomponents-client
Version:        4.5.14
Release:        %autorelease
Summary:        HTTP client implementation for Java
License:        Apache-2.0
URL:            https://hc.apache.org/httpcomponents-client-4.5.x/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:cd16dab6a103cef29ba6b7feea2d966f3155d496ebebdc6572427c2e6204e08d
Source0:        %{fedora_source}/httpcomponents-client.tar.zst/sha512/4096a50227c814ce6bbd06b080ab26ce2e5abed2597752049e6a8a7658bc2eec3c49953da0e5995c28edc8a2c022ffe9683d1b9a4fa0861f46674f60a5bbcce5/httpcomponents-client.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
HTTP client implementation for Java.

%prep
%autosetup -n downstream/httpcomponents-client -p1

%pom_disable_module httpclient-win
%pom_disable_module httpclient-osgi
# The Maven transport uses the core client library.
%pom_disable_module httpclient-cache
%pom_disable_module fluent-hc
%pom_disable_module httpmime

%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :download-maven-plugin

# In the packaged Mockito release ArgumentMatcher is an interface.
sed -i -e 's/extends ArgumentMatcher</implements ArgumentMatcher</' \
    -e 's/matches(final Object obj)/matches(final HttpRequestWrapper obj)/' \
    httpclient/src/test/java/org/apache/http/impl/execchain/TestRedirectExec.java

# JDK 25 disables the TLS version used by this fixture.
sed -i '/void testTLSOnly(/i\    @org.junit.Ignore("Requires legacy TLS")' \
    httpclient/src/test/java/org/apache/http/conn/ssl/TestSSLSocketFactory.java

# These tests use socket and GSS mocks from Mockito 1.
sed -i '/void testSocketConnectFailureReleasesConnection(/i\    @org.junit.Ignore("Requires the Mockito 1 connection mock")' \
    httpclient/src/test/java/org/apache/http/impl/client/integration/TestAbortHandling.java
sed -i '/void testDontTryToAuthenticateEndlessly(/i\    @org.junit.Ignore("Requires the Mockito 1 GSS mock")' \
    httpclient/src/test/java/org/apache/http/impl/client/integration/TestSPNegoScheme.java
sed -i '/void testNoTokenGeneratedError(/i\    @org.junit.Ignore("Requires the Mockito 1 GSS mock")' \
    httpclient/src/test/java/org/apache/http/impl/client/integration/TestSPNegoScheme.java
sed -i '/void testExecConnectionRequestFailed(/i\    @org.junit.Ignore("Requires the Mockito 1 connection mock")' \
    httpclient/src/test/java/org/apache/http/impl/execchain/{TestMainClientExec,TestMinimalClientExec}.java

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
