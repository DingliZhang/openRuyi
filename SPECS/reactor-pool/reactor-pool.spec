# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reactor-pool
Version:        1.3.1
Release:        %autorelease
Summary:        Reactive resource pools for Project Reactor
License:        Apache-2.0
URL:            https://github.com/reactor/reactor-pool
VCS:            git:https://github.com/reactor/reactor-pool.git
#!RemoteAsset:  sha256:7fca1b7a8b5e33d032c9523830d02ee7acca2f9b059c2aa6f24cbe8cebb3b904
Source0:        https://codeload.github.com/reactor/reactor-pool/tar.gz/refs/tags/v%{version}#/reactor-pool-v%{version}.tar.gz
#!RemoteAsset:  sha256:82edd3935ec56ae61e150583c858bc89987e383c66784fac5710bff7f5e64df1
Source1:        https://maven.aliyun.com/repository/central/io/projectreactor/addons/reactor-pool/%{version}/reactor-pool-%{version}.pom
#!RemoteAsset:  sha256:e099ba0d935b65e5d95a7507bbed515fac033818e889f978d2fed64bbec1c051
Source2:        https://maven.aliyun.com/repository/central/io/projectreactor/addons/reactor-pool-micrometer/%{version}/reactor-pool-micrometer-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.micrometer:micrometer-bom:pom:)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Reactor Pool manages the acquisition, reuse and disposal of resources
through non-blocking Reactor publishers. The Micrometer integration
records pool utilization and acquisition times.

%prep
%autosetup
# Build the Gradle modules from source with their published Maven metadata.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.projectreactor.addons</groupId>
  <artifactId>reactor-pool-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>reactor-pool</module>
    <module>reactor-pool-micrometer</module>
  </modules>
</project>
EOF
%mvn_package :reactor-pool-reactor __noinstall
cp -p %{SOURCE1} reactor-pool/pom.xml
cp -p %{SOURCE2} reactor-pool-micrometer/pom.xml

%pom_add_plugin :maven-jar-plugin reactor-pool '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>reactor.pool</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin :maven-jar-plugin reactor-pool-micrometer '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>reactor.pool.micrometer</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
