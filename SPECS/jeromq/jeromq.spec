# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jeromq
Version:        0.6.0
Release:        %autorelease
Summary:        Java implementation of ZeroMQ messaging
License:        MPL-2.0
URL:            https://github.com/zeromq/jeromq
VCS:            git:https://github.com/zeromq/jeromq.git
#!RemoteAsset:  sha256:53a7350eac8340fa0f5b0528dbba224422cdbcb99d1bdf7a75ad899be25e7159
Source0:        https://codeload.github.com/zeromq/jeromq/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Bound the push/pull regression test and propagate worker failures.
Patch2000:      2000-bound-push-pull-test.patch

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(eu.neilalexander:jnacl)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
JeroMQ implements ZeroMQ messaging patterns, transports and socket APIs
in Java. It uses JNaCl to implement the CURVE protocol.

%prep
%autosetup -p1
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

# Exercise hostname resolution with the local resolver in the offline build.
sed -i '/void testResolvedToString()/,/^    }/s/"google.com:90"/"localhost:90"/' \
    src/test/java/zmq/io/net/TestAddress.java
sed -i '/void testGoodIP46Google()/,/^    }/s/"www.google.com:80"/"localhost:80"/' \
    src/test/java/zmq/io/net/tcp/TcpAddressTest.java

# The failed handshake deliberately leaves no receiver for a blocking send.
sed -i '/void testZMonitorCurveKo()/,/^    }/s/client.send("hello");/client.send("hello", ZMQ.DONTWAIT);/' \
    src/test/java/org/zeromq/ZMonitorTest.java

%files -f .mfiles
%doc AUTHORS CHANGELOG.md README.md
%license LICENSE

%changelog
%autochangelog
