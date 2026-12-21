# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           resilience4j
Version:        2.4.0
Release:        %autorelease
Summary:        Circuit breaker and resilience utilities for Java
License:        Apache-2.0
URL:            https://github.com/resilience4j/resilience4j
VCS:            git:https://github.com/resilience4j/resilience4j.git
#!RemoteAsset:  sha256:5ff3504e8274d6931e4112c4cbd7dc41a40e7b90df72208891fcf505e7fb418b
Source0:        https://codeload.github.com/resilience4j/resilience4j/tar.gz/refs/tags/v%{version}#/resilience4j-%{version}.tar.gz
#!RemoteAsset:  sha256:a455d9d4ea295dfacd799f5122dfbe0ba263dd66a349717a9ec093fe112b583a
Source1:        https://maven.aliyun.com/repository/central/io/github/resilience4j/resilience4j-core/%{version}/resilience4j-core-%{version}.pom
#!RemoteAsset:  sha256:e44f350e74b7710a36b8db281af45e65092d1ed539de046de31e650f3e053c2e
Source2:        https://maven.aliyun.com/repository/central/io/github/resilience4j/resilience4j-circuitbreaker/%{version}/resilience4j-circuitbreaker-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Resilience4j limits calls to unavailable services and supports recovering
from transient failures. This package includes the core and circuit
breaker libraries used by the Oracle Cloud Infrastructure SDK.

%prep
%autosetup -n resilience4j-%{version}

cp -p %{SOURCE1} resilience4j-core/pom.xml
cp -p %{SOURCE2} resilience4j-circuitbreaker/pom.xml
cat >pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.github.resilience4j</groupId>
  <artifactId>resilience4j-build</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>resilience4j-core</module>
    <module>resilience4j-circuitbreaker</module>
  </modules>
</project>
EOF
%mvn_package :resilience4j-build __noinstall
%pom_add_dep com.google.code.findbugs:jsr305:any:provided resilience4j-core
for part in core circuitbreaker; do
    %pom_xpath_set "pom:dependency[pom:artifactId='slf4j-api']/pom:scope" compile "resilience4j-$part"
    %pom_add_plugin :maven-jar-plugin "resilience4j-$part" "
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>io.github.resilience4j.$part</Automatic-Module-Name>
          </manifestEntries>
        </archive>
      </configuration>"
done

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt COPYRIGHT.txt

%changelog
%autochangelog
