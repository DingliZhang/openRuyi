# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           micrometer-tracing
Version:        1.8.1
Release:        %autorelease
Summary:        Distributed tracing API for Micrometer
License:        Apache-2.0
URL:            https://github.com/micrometer-metrics/tracing
VCS:            git:https://github.com/micrometer-metrics/tracing.git
#!RemoteAsset:  sha256:6e6b39134e899e328ac7a538e2b4f2a04f9de11215365bb2616b7f809fe834e2
Source0:        https://codeload.github.com/micrometer-metrics/tracing/tar.gz/refs/tags/v%{version}#/micrometer-tracing-v%{version}.tar.gz
#!RemoteAsset:  sha256:00af2c936c0ac1a9e00317f77f9f08cc715dfb128696309dacf17daf294226b5
Source1:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-tracing/%{version}/micrometer-tracing-%{version}.pom
#!RemoteAsset:  sha256:5d1382e5e8a2052e9901484d5c863350c19f065fa4f4f415f97d7c90e43eb28c
Source2:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-tracing-bom/%{version}/micrometer-tracing-bom-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(aopalliance:aopalliance)
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(io.micrometer:context-propagation)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.micrometer:micrometer-observation)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.aspectj:aspectjweaver)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Micrometer Tracing provides a common API for creating and propagating
spans across service boundaries. It integrates tracing with Micrometer
observations and context propagation.

%prep
%autosetup -n tracing-%{version}
# Build the Gradle modules from source with their published Maven metadata.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.micrometer</groupId>
  <artifactId>micrometer-tracing-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>micrometer-tracing</module>
    <module>micrometer-tracing-bom</module>
  </modules>
</project>
EOF
%mvn_package :micrometer-tracing-reactor __noinstall
cp -p %{SOURCE1} micrometer-tracing/pom.xml
cp -p %{SOURCE2} micrometer-tracing-bom/pom.xml

%pom_add_plugin :maven-jar-plugin micrometer-tracing '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>micrometer.tracing</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
