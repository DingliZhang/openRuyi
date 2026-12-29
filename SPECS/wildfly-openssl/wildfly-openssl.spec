# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wildfly-openssl
Version:        2.3.0.Final
Release:        %autorelease
Summary:        WildFly OpenSSL provider for Java TLS
License:        Apache-2.0
URL:            https://github.com/wildfly-security/wildfly-openssl
VCS:            git:https://github.com/wildfly-security/wildfly-openssl.git
#!RemoteAsset:  sha256:0d82aba3cdab7f55bda26bb8a1110edd10bda55b81b763dc611c3329cfd8025c
Source0:        https://codeload.github.com/wildfly-security/wildfly-openssl/tar.gz/refs/tags/%{version}#/wildfly-openssl-%{version}.tar.gz
#!RemoteAsset:  sha256:a70e8c04759f2acc8088f885a2c505c2000f1b247514c47e731e6ce1ae345992
Source1:        https://codeload.github.com/wildfly-security/wildfly-openssl-natives/tar.gz/refs/tags/%{version}#/wildfly-openssl-natives-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.wildfly.common:wildfly-common)
# wfssl opens libssl and libcrypto with dlopen.
Requires:       openssl%{?_isa}

# The WildFly SSL provider loads this JNI bridge to OpenSSL.
%global __provides_exclude_from ^%{_libdir}/libwfssl[.]so$

%description
WildFly OpenSSL provides a Java Secure Socket Extension provider backed by
the system OpenSSL libraries. The native interface is built from the
matching wfssl sources.

%prep
%autosetup -a 1
# The combined artifact repacks native binaries for multiple platforms.
%pom_disable_module combined
%pom_remove_plugin :maven-checkstyle-plugin java
# The Java 11 target provides sun.misc.Unsafe from jdk.unsupported.
%pom_remove_plugin :maven-dependency-plugin java
%pom_xpath_remove pom:additionalClasspathElements java

%build -a
native=%{name}-natives-%{version}/libwfssl
%{__cc} %{build_cflags} -std=gnu17 -fPIC -I"$native/include" \
    -I%{java_home}/include -I%{java_home}/include/linux \
    -shared -pthread %{build_ldflags} -Wl,-z,defs -o libwfssl.so "$native"/src/*.c -ldl

%install -a
install -Dpm0755 libwfssl.so %{buildroot}%{_libdir}/libwfssl.so

%files -f .mfiles
%doc README.md
%license LICENSE.txt
%{_libdir}/libwfssl.so

%changelog
%autochangelog
