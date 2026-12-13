# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netty
Version:        4.2.7.Final
Release:        %autorelease
Summary:        Asynchronous network application framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT
URL:            https://netty.io/
VCS:            git:https://github.com/netty/netty.git
#!RemoteAsset:  sha256:f0715ab2ad127bba2e7ebc1b8402979241e5c607f5d7df0bec549224f3df5951
Source0:        https://codeload.github.com/netty/netty/tar.gz/refs/tags/netty-%{version}#/netty-%{version}.tar.gz
ExclusiveArch:  x86_64 riscv64
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -- -Plinux-native-dependencies -DskipITs=true

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(ant-contrib:ant-contrib)
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(com.aayushatharva.brotli4j:brotli4j)
BuildRequires:  mvn(com.aayushatharva.brotli4j:native-linux-%{_target_cpu})
BuildRequires:  mvn(com.barchart.udt:barchart-udt-bundle)
BuildRequires:  mvn(com.fasterxml:aalto-xml)
BuildRequires:  mvn(com.github.jponge:lzma-java)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.protobuf.nano:protobuf-javanano)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.jcraft:jzlib)
BuildRequires:  mvn(com.ning:compress-lzf)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.github.artsok:rerunner-jupiter)
BuildRequires:  mvn(io.github.dmlloyd.module-info:module-info)
BuildRequires:  mvn(io.netty:netty-tcnative-classes)
BuildRequires:  mvn(io.netty:netty-tcnative::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(kr.motd.maven:os-maven-plugin)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.directory.server:apacheds-protocol-dns)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.basepom.maven:duplicate-finder-maven-plugin)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bctls-jdk18on)
BuildRequires:  mvn(org.codehaus.gmaven:groovy-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.fusesource.hawtjni:hawtjni-maven-plugin)
BuildRequires:  mvn(org.graalvm.nativeimage:svm)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.jboss.marshalling:jboss-marshalling)
BuildRequires:  mvn(org.jboss.marshalling:jboss-marshalling-river)
BuildRequires:  mvn(org.jboss.marshalling:jboss-marshalling-serial)
BuildRequires:  mvn(org.jboss:jdk-misc)
BuildRequires:  mvn(org.jctools:jctools-core)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.lz4:lz4-java)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.reflections:reflections)
BuildRequires:  mvn(org.rxtx:rxtx)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.tukaani:xz)
BuildRequires:  netty-jni-util
%ifarch x86_64
BuildRequires:  mvn(software.amazon.cryptools:AmazonCorrettoCryptoProvider::linux-x86_64:)
%endif

%description
Netty provides asynchronous transports, buffers and protocol implementations
for network applications. This package includes the Linux epoll
and io_uring classifiers for the host architecture alongside the Java modules.

%prep
%autosetup -n netty-netty-%{version}

# The Unix transport archive is linked into both epoll and io_uring.
# Start it with the packaged JNI objects and ship the matching public header.
%pom_remove_dep :netty-jni-util transport-native-unix-common
%pom_remove_plugin :maven-dependency-plugin transport-native-unix-common
sed -i '/$(AR) rcs/i\	cp %{_libdir}/libnetty_jni_util.a $@' transport-native-unix-common/Makefile
install -Dpm 0644 %{_includedir}/netty_jni_util.h \
    transport-native-unix-common/target/netty-jni-util/netty_jni_util.h
cp -p %{_licensedir}/netty-jni-util/NOTICE.txt NOTICE.jni-util

# The distribution OpenJDK provider loads its JNI library from the system.
%pom_xpath_set pom:properties/pom:conscrypt.artifactId conscrypt-openjdk
rm -f .mvn/wrapper/maven-wrapper.jar

# Publication and network-dependent API comparison do not run in RPM builds.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :revapi-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :xml-maven-plugin
%pom_remove_plugin :forbiddenapis

# Upstream e8c652238cd8 removed the last Caliper benchmarks from UDT.
%pom_remove_dep com.google.caliper:caliper . transport-udt

# Preserve Java APIs and compile the Linux native transports locally.
%pom_disable_module resolver-dns-native-macos
%pom_disable_module transport-native-kqueue
%pom_xpath_set pom:properties/pom:tcnative.classifier linux-%{_target_cpu}

for pom in all codec-http3; do
    %pom_xpath_remove "//pom:dependency[pom:classifier and starts-with(pom:classifier, 'linux-') and pom:classifier!='linux-%{_target_cpu}']" "$pom"
    %pom_xpath_remove "//pom:dependency[pom:classifier and (starts-with(pom:classifier, 'osx-') or starts-with(pom:classifier, 'windows-'))]" "$pom"
done

# Drop only unsupported deployment profiles from the packaged aggregate POM.
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='mac' or pom:id='native-dependencies']" all
%pom_xpath_remove "//pom:dependency[pom:groupId='com.aayushatharva.brotli4j' and starts-with(pom:artifactId, 'native-') and pom:artifactId!='native-linux-%{_target_cpu}']" codec-compression

# Restore native QUIC after packaging the pinned BoringSSL and quiche sources
# and their offline Rust dependencies. Keep the HTTP/3 and QUIC Java APIs.
%pom_disable_module codec-native-quic
%pom_remove_dep :netty-codec-native-quic all codec-http3
%pom_remove_plugin :netty-incubator-h3spec-maven-plugin codec-http3

# These suites exercise external tooling such as Karaf, container runtimes,
# h2spec, Autobahn, and Graal Native Image. The ordinary unit suites remain.
for module in testsuite-autobahn testsuite-http2 testsuite-jpms testsuite-karaf \
    testsuite-osgi testsuite-shading testsuite-native testsuite-native-image \
    testsuite-native-image-client testsuite-native-image-client-runtime-init \
    transport-blockhound-tests microbench example; do
    %pom_disable_module "$module"
done

# Corretto's native test provider does not publish a RISC-V binary.
%ifarch riscv64
%pom_remove_dep -r software.amazon.cryptools:AmazonCorrettoCryptoProvider
%pom_add_plugin :maven-compiler-plugin handler '<configuration><testExcludes><testExclude>**/AmazonCorrettoSslEngineTest.java</testExclude></testExcludes></configuration>'
%endif

# XMvn otherwise drops the attached Linux artifacts at installation.
%mvn_package :netty-transport-native-unix-common:jar:linux-%{_target_cpu}: __default
%mvn_package :netty-transport-native-epoll:jar:linux-%{_target_cpu}: __default
%mvn_package :netty-transport-native-io_uring:jar:linux-%{_target_cpu}: __default

%build -p
export JAVA_HOME=%{java_home}

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt NOTICE.jni-util

%changelog
%autochangelog
