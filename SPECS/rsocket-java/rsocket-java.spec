# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rsocket-java
Version:        1.1.5
Release:        %autorelease
Summary:        Java implementation of the RSocket protocol
License:        Apache-2.0
URL:            https://github.com/rsocket/rsocket-java
VCS:            git:https://github.com/rsocket/rsocket-java.git
#!RemoteAsset:  sha256:553cda3a6b0b9d0e6df0ad92bbd399877996825004ce8a8e32f8bbb559d69800
Source0:        https://codeload.github.com/rsocket/rsocket-java/tar.gz/refs/tags/%{version}#/rsocket-java-%{version}.tar.gz
#!RemoteAsset:  sha256:f8ec7d32183396aeed0e65d0a93962daf10c59badacbfb2ed3db18622212d241
Source1:        https://maven.aliyun.com/repository/central/io/rsocket/rsocket-core/%{version}/rsocket-core-%{version}.pom
#!RemoteAsset:  sha256:d9503192fa262611c65269e63b04671fc1cefeb24a6b75b64170d73205c7b0db
Source2:        https://maven.aliyun.com/repository/central/io/rsocket/rsocket-transport-netty/%{version}/rsocket-transport-netty-%{version}.pom
#!RemoteAsset:  sha256:425bda7144c0f0fa1f566c41749e8ab73003b35935463351518f3c322c3b2656
Source3:        https://maven.aliyun.com/repository/central/io/rsocket/rsocket-transport-local/%{version}/rsocket-transport-local-%{version}.pom
#!RemoteAsset:  sha256:e62bd9bdd90dd86a51d74c5347b64d259664ce9445b854a850b5b50e54377ac8
Source4:        https://maven.aliyun.com/repository/central/io/rsocket/rsocket-load-balancer/%{version}/rsocket-load-balancer-%{version}.pom
#!RemoteAsset:  sha256:33e4c62a6d3331007cc86883a90f198b0db0cc5b57e86e3079c8005197d352ec
Source5:        https://maven.aliyun.com/repository/central/io/rsocket/rsocket-micrometer/%{version}/rsocket-micrometer-%{version}.pom
#!RemoteAsset:  sha256:0a4e1375cc8c14ecfe31221940681798ef8a7b8af6e8968e363f15c0ed478c3f
Source6:        https://maven.aliyun.com/repository/central/io/rsocket/rsocket-bom/%{version}/rsocket-bom-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Use public Java and Micrometer APIs in RSocket.
Patch1000:      1000-use-public-java-and-micrometer-apis.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.micrometer:micrometer-tracing)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.projectreactor.netty:reactor-netty-core)
BuildRequires:  mvn(io.projectreactor.netty:reactor-netty-http)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.jctools:jctools-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
RSocket Java provides bidirectional reactive messaging over TCP,
WebSocket and local transports. It includes support for backpressure,
load balancing, Micrometer metrics and distributed tracing.

%prep
%autosetup -p1
# Build the Gradle modules from source with their published Maven metadata.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.rsocket</groupId>
  <artifactId>rsocket-java-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>rsocket-core</module>
    <module>rsocket-transport-netty</module>
    <module>rsocket-transport-local</module>
    <module>rsocket-load-balancer</module>
    <module>rsocket-micrometer</module>
    <module>rsocket-bom</module>
  </modules>
</project>
EOF
%mvn_package :rsocket-java-reactor __noinstall
cp -p %{SOURCE1} rsocket-core/pom.xml
cp -p %{SOURCE2} rsocket-transport-netty/pom.xml
cp -p %{SOURCE3} rsocket-transport-local/pom.xml
cp -p %{SOURCE4} rsocket-load-balancer/pom.xml
cp -p %{SOURCE5} rsocket-micrometer/pom.xml
cp -p %{SOURCE6} rsocket-bom/pom.xml

# Use the system JCTools queue in place of the bundled implementation.
rm -rf rsocket-core/src/main/java/io/rsocket/internal/jctools
sed -i 's/io\.rsocket\.internal\.jctools\./org.jctools./' \
    rsocket-core/src/main/java/io/rsocket/internal/UnboundedProcessor.java
%pom_add_dep org.jctools:jctools-core rsocket-core

# Gradle implementation dependencies are needed on the compile path.
%pom_xpath_set "pom:dependency[pom:artifactId='slf4j-api']/pom:scope" compile \
    rsocket-core rsocket-load-balancer rsocket-micrometer

%pom_add_plugin :maven-jar-plugin rsocket-core '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>rsocket.core</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin :maven-jar-plugin rsocket-transport-netty '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>rsocket.transport.netty</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin :maven-jar-plugin rsocket-transport-local '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>rsocket.transport.local</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin :maven-jar-plugin rsocket-micrometer '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>rsocket.micrometer</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
