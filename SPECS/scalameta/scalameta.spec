# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scalameta
Version:        4.17.4
Release:        %autorelease
Summary:        Scala syntax trees, parsers and SemanticDB support
License:        BSD-3-Clause
URL:            https://github.com/scalameta/scalameta
VCS:            git:https://github.com/scalameta/scalameta.git
#!RemoteAsset:  sha256:6de7c656a9968087998e30af9b3fcf54472ea8d2c7575702525af512392c2055
Source0:        https://codeload.github.com/scalameta/scalameta/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:b0f30aae4560809f36252b0a27b2761d194a49ab52c68e6d15e3317f3bd793ab
Source1:        https://maven.aliyun.com/repository/central/org/scalameta/common_2.13/%{version}/common_2.13-%{version}.pom
#!RemoteAsset:  sha256:8612cedc2ddc46e16da264c130d927477f8064b40fe2c76ff039efefa143c7e6
Source2:        https://maven.aliyun.com/repository/central/org/scalameta/io_2.13/%{version}/io_2.13-%{version}.pom
#!RemoteAsset:  sha256:7a99f7957a86757546d3d3c8062a321c13a7466e259babd518ecb3e4a272328d
Source3:        https://maven.aliyun.com/repository/central/org/scalameta/trees_2.13/%{version}/trees_2.13-%{version}.pom
#!RemoteAsset:  sha256:2abc5391bb63d0ffeb1d4f67f7d1d9136e71474d24b4e2867830246ffe246133
Source4:        https://maven.aliyun.com/repository/central/org/scalameta/parsers_2.13/%{version}/parsers_2.13-%{version}.pom
#!RemoteAsset:  sha256:a94df9676dbda0339218c6b529dd4a9d195d318b79a8299c178641ac32d7b013
Source5:        https://maven.aliyun.com/repository/central/org/scalameta/scalameta_2.13/%{version}/scalameta_2.13-%{version}.pom
#!RemoteAsset:  sha256:a73f36fe511f0f12bb17b87257dc4a568ea6cf9271160026ca87298885269f65
Source6:        https://maven.aliyun.com/repository/central/org/scalameta/semanticdb-shared_2.13/%{version}/semanticdb-shared_2.13-%{version}.pom
#!RemoteAsset:  sha256:5ceaa2408f851d7ffc363660f9cbfa270a2a19483c1379254edffce3ddd83d25
Source7:        https://maven.aliyun.com/repository/central/org/scalameta/common2_2.13/%{version}/common2_2.13-%{version}.pom
#!RemoteAsset:  sha256:cb6acbcbf896e73fc044d2fead2051c0f2e6c60f8d85c12af3ddc0342b228d44
Source8:        https://maven.aliyun.com/repository/central/org/scalameta/trees2_2.13/%{version}/trees2_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  protobuf-25-compiler
BuildRequires:  java-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.lihaoyi:fastparse_2.13)
BuildRequires:  mvn(com.lihaoyi:sourcecode_2.13)
BuildRequires:  mvn(com.thesamet.scalapb:compilerplugin_2.13)
BuildRequires:  mvn(com.thesamet.scalapb:protoc-gen_2.13)
BuildRequires:  mvn(com.thesamet.scalapb:scalapb-runtime_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang.modules:scala-collection-compat_2.13)
BuildRequires:  mvn(org.portable-scala:portable-scala-reflect_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.scala-lang:scalap)

%description
Scalameta provides APIs for inspecting, parsing and transforming Scala
code. The shared SemanticDB library exposes symbol information, source
positions and diagnostics to the Spark Connect client.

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
    <module>common2</module>
    <module>common</module>
    <module>io</module>
    <module>trees2</module>
    <module>trees</module>
    <module>parsers</module>
    <module>scalameta</module>
    <module>semanticdb-shared</module>
  </modules>
</project>
POM
%mvn_package :%{name}-reactor __noinstall
# Use the source sets selected by mergedModule in build.sbt.
copy_sources() {
    local target="$1" module source
    shift
    mkdir -p "$target/src/main/scala"
    for module in "$@"; do
        for source in shared/src/main/scala shared/src/main/scala-2 shared/src/main/scala-2.13 jvm/src/main/scala; do
            if test -d "$module/$source"; then
                cp -a "$module/$source/." "$target/src/main/scala/"
            fi
        done
    done
}
copy_sources common2 scalameta/common2
copy_sources common scalameta/common
copy_sources io scalameta/io
copy_sources trees2 scalameta/{trees2,tokenizers2,tokens2,dialects2,inputs2}
copy_sources trees scalameta/{trees,tokenizers}
copy_sources parsers scalameta/{parsers,quasiquotes,transversers,transversers2}
copy_sources scalameta scalameta/{scalameta,contrib}
copy_sources semanticdb-shared semanticdb/semanticdb
mkdir -p common2/src/main/scala/scala/meta/internal
cat >common2/src/main/scala/scala/meta/internal/BuildInfo.scala <<'SCALA'
package scala.meta.internal
object BuildInfo { val version = "%{version}" }
SCALA

# Generate the SemanticDB messages with ScalaPB and the matching Protobuf API.
schema=semanticdb/semanticdb/shared/src/main/proto
jar xf %{_javadir}/scalapb/scalapb-runtime_2.13.jar scalapb/scalapb.proto
cat > protoc-gen-scala <<'SCRIPT'
#!/bin/sh
exec %{_bindir}/java -cp '%{_javadir}/scalapb/*:%{_javadir}/scala/*:%{_javadir}/scala-collection-compat/*:%{_javadir}/protoc-bridge/*:%{_javadir}/protobuf-25/*' scalapb.ScalaPbCodeGenerator
SCRIPT
chmod +x protoc-gen-scala
proto_root=$(dirname "$(readlink -f %{_libexecdir}/protobuf-25/protoc)")/..
%{_libexecdir}/protobuf-25/protoc -I "$schema" -I . -I "$proto_root/include" \
    --plugin=protoc-gen-scala=./protoc-gen-scala \
    --scala_out=flat_package:semanticdb-shared/src/main/scala "$schema"/*.proto
cp -p %{SOURCE1} common/pom.xml
cp -p %{SOURCE7} common2/pom.xml
cp -p %{SOURCE8} trees2/pom.xml
cp -p %{SOURCE2} io/pom.xml
cp -p %{SOURCE3} trees/pom.xml
cp -p %{SOURCE4} parsers/pom.xml
cp -p %{SOURCE5} scalameta/pom.xml
cp -p %{SOURCE6} semanticdb-shared/pom.xml
# FastParse is shaded in the published POM but is a normal library here.
%pom_add_dep com.lihaoyi:fastparse_2.13 trees
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in common2 common io trees2 trees parsers scalameta semanticdb-shared; do
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode><args><arg>-Ymacro-annotations</arg></args></configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
