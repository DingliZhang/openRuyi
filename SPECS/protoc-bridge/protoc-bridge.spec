# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           protoc-bridge
Version:        0.10.0
Release:        %autorelease
Summary:        Build tool integration for Protocol Buffers code generators
License:        Apache-2.0
URL:            https://github.com/scalapb/protoc-bridge
VCS:            git:https://github.com/scalapb/protoc-bridge.git
#!RemoteAsset:  sha256:7d4268cdea539806dc9e4e11c3d695e275f79a18619fdfa0a0fe11487b3dcc3c
Source0:        https://codeload.github.com/scalapb/protoc-bridge/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:5657c4804bbb82a707e000e6c2a0135a3b60523905e4ed1380397b8cc983b5f9
Source1:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/protoc-bridge_2.13/%{version}/protoc-bridge_2.13-%{version}.pom
#!RemoteAsset:  sha256:b479f1b3c7c07c32b4ad6a3d7447854554239b01664c5276b4ef1e53f8d4e057
Source2:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/protoc-gen_2.13/%{version}/protoc-gen_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(dev.dirs:directories)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Protoc Bridge connects Scala code generators to the protocol buffer
compiler. It includes the JVM plugin interface used by ScalaPB.

%prep
%autosetup
# Reproduce the upstream Scala source sets using the distribution compiler.
cat >pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.openruyi.build</groupId>
  <artifactId>%{name}-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>bridge</module>
    <module>protoc-gen</module>
  </modules>
</project>
POM
%mvn_package :%{name}-reactor __noinstall
cp -p %{SOURCE1} bridge/pom.xml
cp -p %{SOURCE2} protoc-gen/pom.xml
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in bridge protoc-gen; do
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode></configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done
# Compile against the system Protobuf classes instead of shading them.
%pom_xpath_set "pom:dependency[pom:artifactId='protobuf-java']/pom:scope" compile bridge

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
