# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scalapb
Version:        1.0.0
Release:        %autorelease
Summary:        Scala code generator and runtime for Protocol Buffers
License:        Apache-2.0
URL:            https://github.com/scalapb/ScalaPB
VCS:            git:https://github.com/scalapb/ScalaPB.git
#!RemoteAsset:  sha256:da9de049e0fd4ae16a6a8cc5bc7ea56675cc643ffcf1daf4f616d7318e9faf01
Source0:        https://codeload.github.com/scalapb/ScalaPB/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:628ab57c8d84792b605add9ddddd8d9c881b62218ff12334f969c2cfcb007e47
Source1:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/lenses_2.13/%{version}/lenses_2.13-%{version}.pom
#!RemoteAsset:  sha256:9afb3cf4d296f146c15b011c944974f4ef3ff32de377a3d8344bcfc32eaffcbe
Source2:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/compilerplugin_2.13/%{version}/compilerplugin_2.13-%{version}.pom
#!RemoteAsset:  sha256:43e5fd9b97218a21b80aa8b82bdb11d03174e4a226cd89c6682aeb0d759c7560
Source3:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/scalapb-runtime_2.13/%{version}/scalapb-runtime_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.thesamet.scalapb:protoc-gen_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang.modules:scala-collection-compat_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
ScalaPB generates Scala case classes for Protocol Buffers definitions.
The runtime, lenses and compiler plugin support reading and writing
messages shared with other Protocol Buffers implementations.

%prep
%autosetup -n ScalaPB-%{version}
# Reproduce the upstream Scala source sets using the distribution compiler.
cat >pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.openruyi.build</groupId>
  <artifactId>%{name}-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>lenses</module>
    <module>compiler-plugin</module>
    <module>scalapb-runtime</module>
  </modules>
</project>
POM
%mvn_package :%{name}-reactor __noinstall
# Replicate the JVM source sets and source generation in project/Compiler.
for module in lenses scalapb-runtime; do
    cp -a "$module/src/main/scala-2.13/." "$module/src/main/scala/"
done
for set in scala-2 scalajvm jvm-native; do
    cp -a "scalapb-runtime/src/main/$set/." scalapb-runtime/src/main/scala/
done
mkdir -p scalapb-runtime/src/main/resources compiler-plugin/src/main/java
cp -a protobuf/. scalapb-runtime/src/main/resources/
%{_bindir}/protoc -I protobuf -I %{_includedir} --java_out=compiler-plugin/src/main/java protobuf/scalapb/scalapb.proto
compiler=compiler-plugin/src/main/scala/scalapb/compiler
mkdir -p "$compiler/internal"
sed 's/^package scalapb$/package scalapb.internal/' \
    scalapb-runtime/src/main/scala/scalapb/Encoding.scala > "$compiler/internal/Encoding.scala"
cat > "$compiler/Version.scala" <<'SCALA'
package scalapb.compiler
object Version {
  val scalapbVersion = "%{version}"
  val protobufVersion = "4.37.0"
  val grpcJavaVersion = "1.86.0"
  val scalaBinaryVersion = "2.13"
}
SCALA
cp -p %{SOURCE1} lenses/pom.xml
cp -p %{SOURCE2} compiler-plugin/pom.xml
cp -p %{SOURCE3} scalapb-runtime/pom.xml
# The published 1.0.0 runtime POM declares protobuf-java twice.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:artifactId='protobuf-java'][2]" scalapb-runtime
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in lenses compiler-plugin scalapb-runtime; do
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

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
