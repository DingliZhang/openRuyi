# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scalameta
Version:        4.13.10
Release:        %autorelease
Summary:        Scala syntax trees, parsers and SemanticDB support
License:        BSD-3-Clause
URL:            https://github.com/scalameta/scalameta
VCS:            git:https://github.com/scalameta/scalameta.git
#!RemoteAsset:  sha256:da7f4ce4aebeb1ab6034599f19ba0fbe30e2f3145a9c5624f4eecf6dfc70b099
Source0:        https://codeload.github.com/scalameta/scalameta/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:5f222b271d0e527c98f24400e1c973de2159291fc3df4287f7ddf7283b6ee5ff
Source1:        https://maven.aliyun.com/repository/central/org/scalameta/common_2.13/%{version}/common_2.13-%{version}.pom
#!RemoteAsset:  sha256:4f5c6d848b603ed68781f9f94ef70c80d3acfeda3491efafe0a26e8cece1f9d8
Source2:        https://maven.aliyun.com/repository/central/org/scalameta/io_2.13/%{version}/io_2.13-%{version}.pom
#!RemoteAsset:  sha256:7e623551e0847c8658f6db5a220fec7c1c3681da46187f21e706700677e95674
Source3:        https://maven.aliyun.com/repository/central/org/scalameta/trees_2.13/%{version}/trees_2.13-%{version}.pom
#!RemoteAsset:  sha256:451fe31cbabba689d5be651b616726441d4699f80fae4a81b55614b9d78fe181
Source4:        https://maven.aliyun.com/repository/central/org/scalameta/parsers_2.13/%{version}/parsers_2.13-%{version}.pom
#!RemoteAsset:  sha256:27cba504b5ff17e0ec48a0f5cdd5e5ad3ba578e3382cda07bc34155610ffe366
Source5:        https://maven.aliyun.com/repository/central/org/scalameta/scalameta_2.13/%{version}/scalameta_2.13-%{version}.pom
#!RemoteAsset:  sha256:7e3ff8ba9030f5d6b7f169e320d732fc854adc98db8917ebaa3e2d44e6520a76
Source6:        https://maven.aliyun.com/repository/central/org/scalameta/semanticdb-shared_2.13/%{version}/semanticdb-shared_2.13-%{version}.pom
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
    <module>common</module>
    <module>io</module>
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
copy_sources common scalameta/common
copy_sources io scalameta/io
copy_sources trees scalameta/{trees,tokenizers,tokens,dialects,inputs}
copy_sources parsers scalameta/{parsers,quasiquotes,transversers}
copy_sources scalameta scalameta/{scalameta,contrib}
copy_sources semanticdb-shared semanticdb/semanticdb
mkdir -p common/src/main/scala/scala/meta/internal
cat >common/src/main/scala/scala/meta/internal/BuildInfo.scala <<'SCALA'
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
cp -p %{SOURCE2} io/pom.xml
cp -p %{SOURCE3} trees/pom.xml
cp -p %{SOURCE4} parsers/pom.xml
cp -p %{SOURCE5} scalameta/pom.xml
cp -p %{SOURCE6} semanticdb-shared/pom.xml
# FastParse is shaded in the published POM but is a normal library here.
%pom_add_dep com.lihaoyi:fastparse_2.13 trees
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in common io trees parsers scalameta semanticdb-shared; do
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
