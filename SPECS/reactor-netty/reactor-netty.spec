# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reactor-netty
Version:        1.4.1
Release:        %autorelease
Summary:        Reactive network clients and servers for Project Reactor
License:        Apache-2.0
URL:            https://github.com/reactor/reactor-netty
VCS:            git:https://github.com/reactor/reactor-netty.git
#!RemoteAsset:  sha256:392800349a95f7dedef0e79830e296835186351c818652903db9a2c2b5e96e6f
Source0:        https://codeload.github.com/reactor/reactor-netty/tar.gz/refs/tags/v%{version}#/reactor-netty-v%{version}.tar.gz
#!RemoteAsset:  sha256:207c00f50a297140f7b02b35a2fdd78965090f4f12abfe0860afe0dcdc76e3bd
Source1:        https://maven.aliyun.com/repository/central/io/projectreactor/netty/reactor-netty-core/%{version}/reactor-netty-core-%{version}.pom
#!RemoteAsset:  sha256:8255251c2d031bf40de6f7d3cda03efdc894baa9a2dfef9dd11966c622c6c54d
Source2:        https://maven.aliyun.com/repository/central/io/projectreactor/netty/reactor-netty-http/%{version}/reactor-netty-http-%{version}.pom
#!RemoteAsset:  sha256:8c4e4b1fc0abb3bdb1fc7781f18c83ed35775a391be9981d792e92e34a2cfa9b
Source3:        https://maven.aliyun.com/repository/central/io/projectreactor/netty/reactor-netty/%{version}/reactor-netty-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.micrometer:context-propagation)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.micrometer:micrometer-tracing)
BuildRequires:  mvn(io.netty:netty-codec-haproxy)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-codec-http3)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-resolver-dns)
BuildRequires:  mvn(io.netty:netty-resolver-dns-classes-macos)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-classes-io_uring)
BuildRequires:  mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires:  mvn(io.projectreactor.addons:reactor-pool)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Reactor Netty provides non-blocking TCP, UDP, HTTP and WebSocket
clients and servers using Netty and the Reactor programming model.

%prep
%autosetup
# Build the Gradle modules from source with their published Maven metadata.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.projectreactor.netty</groupId>
  <artifactId>reactor-netty-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>reactor-netty-core</module>
    <module>reactor-netty-http</module>
    <module>reactor-netty</module>
  </modules>
</project>
EOF
%mvn_package :reactor-netty-reactor __noinstall
cp -p %{SOURCE1} reactor-netty-core/pom.xml
cp -p %{SOURCE2} reactor-netty-http/pom.xml
cp -p %{SOURCE3} reactor-netty/pom.xml

# Use the upstream Java 11 and 17 implementations on the Java 17 baseline.
cp -a reactor-netty-core/src/main/java11/. reactor-netty-core/src/main/java/
cp -a reactor-netty-core/src/main/java17/. reactor-netty-core/src/main/java/

# The Gradle build relocates Reactor Pool inside the core JAR.
# Link against the system library from both modules instead.
%pom_add_dep io.projectreactor.addons:reactor-pool reactor-netty-core
find reactor-netty-http/src/main/java -name '*.java' -exec sed -i \
    's/reactor\.netty\.internal\.shaded\.reactor\.pool\./reactor.pool./g' {} +

# Resolve the portable classes. The Netty RPM carries the Linux JNI
# libraries matching the installed architecture.
for module in reactor-netty-core reactor-netty-http; do
    %pom_xpath_remove "pom:dependency[pom:classifier]/pom:classifier" "$module"
    %pom_change_dep :netty-transport-native-epoll io.netty:netty-transport-classes-epoll "$module"
    %pom_change_dep :netty-resolver-dns-native-macos io.netty:netty-resolver-dns-classes-macos "$module"

    # Gradle compileOnly dependencies are absent from the published POMs.
    %pom_add_dep io.micrometer:micrometer-core:any:provided "$module"
    %pom_add_dep io.micrometer:micrometer-tracing:any:provided "$module"
    %pom_add_dep org.slf4j:slf4j-api:any:provided "$module"
done
%pom_add_dep io.micrometer:context-propagation:any:provided reactor-netty-core
%pom_add_dep io.netty:netty-transport-classes-kqueue:any:provided reactor-netty-core
%pom_add_dep io.netty:netty-transport-classes-io_uring:any:provided reactor-netty-core
%pom_add_dep io.netty:netty-codec-haproxy:any:provided reactor-netty-http

%pom_add_plugin :maven-jar-plugin reactor-netty-core '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>reactor.netty.core</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin :maven-jar-plugin reactor-netty-http '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>reactor.netty.http</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin :maven-jar-plugin reactor-netty '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>reactor.netty</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
