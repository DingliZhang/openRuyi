# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json4s
Version:        4.0.7
Release:        %autorelease
Summary:        JSON serialization and Jackson support for Scala
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://json4s.org/
VCS:            git:https://github.com/json4s/json4s.git
#!RemoteAsset:  sha256:7ba728cbc64495a3e8027e7082adc6d0403decbea42c26cac0910fab9b1e2e5b
Source0:        https://codeload.github.com/json4s/json4s/tar.gz/refs/tags/v%{version}#/json4s-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc8d81ced010910196817dac256f72c07a12f61f6c78f278adb36abf5f36bc1
Source1:        https://maven.aliyun.com/repository/central/org/json4s/json4s-ast_2.13/%{version}/json4s-ast_2.13-%{version}.pom
#!RemoteAsset:  sha256:ee86486c8eae57460400be5d1677ebf40c96bb3b2751022123f241bfd5e6dff1
Source2:        https://maven.aliyun.com/repository/central/org/json4s/json4s-scalap_2.13/%{version}/json4s-scalap_2.13-%{version}.pom
#!RemoteAsset:  sha256:d6d892d77533b41eda86537e410644e914aebcd1c959baaf416ec3d8b0057bcf
Source3:        https://maven.aliyun.com/repository/central/org/json4s/json4s-core_2.13/%{version}/json4s-core_2.13-%{version}.pom
#!RemoteAsset:  sha256:05e6ae30a88c8a6a69ec4960d3f5321983c537cd8655ea1e2e30e3dc91c1aa8c
Source4:        https://maven.aliyun.com/repository/central/org/json4s/json4s-jackson-core_2.13/%{version}/json4s-jackson-core_2.13-%{version}.pom
#!RemoteAsset:  sha256:ecae5d078a3309c4a60e7ca6347bce802470a7cfbe651b4d4d865498236f72f1
Source5:        https://maven.aliyun.com/repository/central/org/json4s/json4s-jackson_2.13/%{version}/json4s-jackson_2.13-%{version}.pom
# Original BSD terms for the Scala 2 signature reader in json4s-scalap.
#!RemoteAsset:  sha256:8a52c269ae99fc9a120e205d40071227eb841b53d452e3fc8b9478f67c6b5ff1
Source6:        https://raw.githubusercontent.com/scala/scala/v2.10.7/docs/LICENSE#/scala-2.10.7-LICENSE
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.thoughtworks.paranamer:paranamer)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
json4s provides a common JSON syntax tree, extraction of Scala values
and serialization of case classes. This package includes the JVM core,
Scala signature reader and Jackson integration for Scala 2.13.

%prep
%autosetup
cp -p %{SOURCE1} ast/pom.xml
cp -p %{SOURCE2} scalap/pom.xml
cp -p %{SOURCE3} core/pom.xml
cp -p %{SOURCE4} jackson-core/pom.xml
cp -p %{SOURCE5} jackson/pom.xml
cp -p %{SOURCE6} LICENSE-Scala
sed '/^package /,$d' scalap/src/main/scala/org/json4s/scalap/Memoisable.scala > NOTICE-Scalax

# Use the JVM and Scala 2.13 sources selected by build.sbt.
cp -a ast/jvm/src ast/
cp -a ast/jvm_native/src/main/scala/. ast/src/main/scala/
cp -a ast/shared/src/main/scala/. ast/src/main/scala/
cp -a ast/shared/src/main/scala-2.13+/. ast/src/main/scala/
cp -a core/src/main/scala-2.13+/. core/src/main/scala/
# scalac reads Java declarations but javac must emit the runtime annotation.
mkdir -p core/src/main/java/org/json4s/reflect
mv core/src/main/scala/org/json4s/reflect/PrimaryConstructor.java core/src/main/java/org/json4s/reflect/

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.json4s</groupId>
  <artifactId>json4s-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>ast</module>
    <module>scalap</module>
    <module>core</module>
    <module>jackson-core</module>
    <module>jackson</module>
  </modules>
</project>
EOF
%mvn_package :json4s-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in ast scalap core jackson-core jackson; do
    %pom_xpath_remove "pom:dependency[pom:scope='test']" "$module"
    %pom_xpath_set "pom:dependency[pom:artifactId='scala-library']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode></configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

# Json4sScalaModule reads the project metadata normally emitted by sbt-buildinfo.
sbt_version="$(sed -n 's/^sbt.version=//p' project/build.properties)"
cat > ast/src/main/scala/org/json4s/BuildInfo.scala <<EOF
package org.json4s
case object BuildInfo {
  val name = "json4s-ast"
  val organization = "org.json4s"
  val version = "%{version}"
  val scalaVersion = "$scala_version"
  val sbtVersion = "$sbt_version"
}
EOF

%build -p
# Run the upstream generator, including the Scala 2.13 automatic writers.
mkdir codegen
scalac -d codegen project/CodeGen.scala
scala -cp codegen -e '
  import java.nio.file.{Files, Paths}
  val dir = Paths.get("ast/src/main/scala/org/json4s")
  Files.writeString(dir.resolve("ReaderFunctions.scala"), CodeGen.reader)
  Files.writeString(dir.resolve("WriterFunctions.scala"), CodeGen.writer(true))
  Files.writeString(dir.resolve("FormatFunctions.scala"), CodeGen.format)
'

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-Scala NOTICE-Scalax

%changelog
%autochangelog
