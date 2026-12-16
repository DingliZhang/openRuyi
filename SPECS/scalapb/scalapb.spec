# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scalapb
Version:        0.11.15
Release:        %autorelease
Summary:        Scala code generator and runtime for Protocol Buffers
License:        Apache-2.0
URL:            https://github.com/scalapb/ScalaPB
VCS:            git:https://github.com/scalapb/ScalaPB.git
#!RemoteAsset:  sha256:0954df52d5fc78b16650e20f02f2983ce7c1d028ffc9f844245420d82a8e3587
Source0:        https://codeload.github.com/scalapb/ScalaPB/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:ccffd4c0524dffc81d832233da8915b71206c4433b4d16e253d88ebca97fd994
Source1:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/lenses_2.13/%{version}/lenses_2.13-%{version}.pom
#!RemoteAsset:  sha256:d776f7072d961a7f90d468484675c9d278c1aa6a1a968de24cea73f49ef01e25
Source2:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/compilerplugin_2.13/%{version}/compilerplugin_2.13-%{version}.pom
#!RemoteAsset:  sha256:f0d3d11025327498557d7f6b7b53c90e1088811a12526252e1b51e4f13cd4a0e
Source3:        https://maven.aliyun.com/repository/central/com/thesamet/scalapb/scalapb-runtime_2.13/%{version}/scalapb-runtime_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  protobuf-25-compiler
BuildRequires:  mvn(com.github.ghik:silencer-lib_2.13.18)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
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
%{_libexecdir}/protobuf-25/protoc -I protobuf -I $(dirname "$(readlink -f %{_libexecdir}/protobuf-25/protoc)")/../include --java_out=compiler-plugin/src/main/java protobuf/scalapb/scalapb.proto
compiler=compiler-plugin/src/main/scala/scalapb/compiler
mkdir -p "$compiler/internal"
sed 's/^package scalapb$/package scalapb.internal/' \
    scalapb-runtime/src/main/scala/scalapb/Encoding.scala > "$compiler/internal/Encoding.scala"
cat > "$compiler/Version.scala" <<'SCALA'
package scalapb.compiler
object Version {
  val scalapbVersion = "%{version}"
  val protobufVersion = "3.19.6"
  val grpcJavaVersion = "1.61.0"
}
SCALA
cp -p %{SOURCE1} lenses/pom.xml
cp -p %{SOURCE2} compiler-plugin/pom.xml
cp -p %{SOURCE3} scalapb-runtime/pom.xml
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
# ScalaPB uses the Protobuf 3 descriptor and extension APIs.
pb_version="$(rpm -q --qf '%%{VERSION}' protobuf-25-java)"
%pom_xpath_set "pom:dependency[pom:artifactId='protobuf-java']/pom:version" "$pb_version" compiler-plugin scalapb-runtime
# The Silencer annotation library follows the compiler's full ABI version.
for module in lenses compiler-plugin scalapb-runtime; do
    %pom_change_dep 'com.github.ghik:silencer-lib_2.13.12' ":silencer-lib_$scala_version" "$module"
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
