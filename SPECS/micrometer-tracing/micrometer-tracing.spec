# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           micrometer-tracing
Version:        1.8.0
Release:        %autorelease
Summary:        Distributed tracing API for Micrometer
License:        Apache-2.0
URL:            https://github.com/micrometer-metrics/tracing
VCS:            git:https://github.com/micrometer-metrics/tracing.git
#!RemoteAsset:  sha256:aaf2edea5d92b99dfabacf542e4ce94ca298813cdca578639388ba8ea05aac7c
Source0:        https://codeload.github.com/micrometer-metrics/tracing/tar.gz/refs/tags/v%{version}#/micrometer-tracing-v%{version}.tar.gz
#!RemoteAsset:  sha256:ee6b9ebeb655fdd03417e3315f73606e81e997d70c15ee35edb0fca8177c6a74
Source1:        https://maven.aliyun.com/repository/central/io/micrometer/micrometer-tracing/%{version}/micrometer-tracing-%{version}.pom
#!RemoteAsset:  sha256:e60a31674ca72de80238a23e3d740a820c9ce736916d9092153f604c57160fef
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
