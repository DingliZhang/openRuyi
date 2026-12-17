# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global boilerplate_version 0.7.0
%global pekko_repo https://maven.aliyun.com/repository/central/org/apache/pekko

Name:           apache-pekko
Version:        1.4.0
Release:        %autorelease
Summary:        Apache Pekko actors, streams and remoting for Scala 2.12
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND Unlicense
URL:            https://pekko.apache.org/
VCS:            git:https://github.com/apache/pekko.git
#!RemoteAsset:  sha256:1bf127db5bf4424262612e2bd6836191b015ddf46bbea325891a3d5e4c37fa3b
Source0:        https://codeload.github.com/apache/pekko/tar.gz/refs/tags/v%{version}#/pekko-%{version}.tar.gz
# Use the POMs published by the upstream sbt build.
#!RemoteAsset:  sha256:0d1f4de3fd116ef38b9bd934d5a5c5bfe302a76199148e559d12958fb591eda8
Source1:        %{pekko_repo}/pekko-actor_2.12/%{version}/pekko-actor_2.12-%{version}.pom
#!RemoteAsset:  sha256:71fd7dc20d52ab1131b3b0b45ef633edb165b799dead78a4728ce71e8f8f8a91
Source2:        %{pekko_repo}/pekko-protobuf-v3_2.12/%{version}/pekko-protobuf-v3_2.12-%{version}.pom
#!RemoteAsset:  sha256:081ef5a6150cdccee513c10646d5970ed0b30aa6283ff8a9f5bbeb6cca92d51d
Source3:        %{pekko_repo}/pekko-stream_2.12/%{version}/pekko-stream_2.12-%{version}.pom
#!RemoteAsset:  sha256:87fbefb1e3bf4f4021437da4fb286ae0aa5ebc900dde4935b30364a823c73741
Source4:        %{pekko_repo}/pekko-pki_2.12/%{version}/pekko-pki_2.12-%{version}.pom
#!RemoteAsset:  sha256:af3f992ce6f5a1db2124548c4b2586132b1abd59c06b2d7a19e53f1f120e2350
Source5:        %{pekko_repo}/pekko-remote_2.12/%{version}/pekko-remote_2.12-%{version}.pom
#!RemoteAsset:  sha256:15f907720623fad83a4332827a529e2e8c54bad093c7e05efd14224544820269
Source6:        %{pekko_repo}/pekko-slf4j_2.12/%{version}/pekko-slf4j_2.12-%{version}.pom
# Pekko uses this source generator for functions, tuples and stream stages.
#!RemoteAsset:  sha256:34edd20544cde3625938b76354e6242a023b5517adde183c013712b25260a2c2
Source7:        https://codeload.github.com/sbt/sbt-boilerplate/tar.gz/refs/tags/v%{boilerplate_version}#/sbt-boilerplate-%{boilerplate_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Make the optional Aeron UDP transport unavailable without Aeron.
Patch0:         2000-build-without-aeron.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.hierynomus:asn-one)
BuildRequires:  mvn(com.typesafe:config)
BuildRequires:  mvn(com.typesafe:ssl-config-core_2.12)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.agrona:agrona)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.scala-lang.modules:scala-java8-compat_2.12)
BuildRequires:  mvn(org.scala-lang.modules:scala-parser-combinators_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Pekko provides concurrent actors, reactive streams and remote
messaging on the JVM. This package includes classic Netty transport,
Artery TCP and TLS, public key support and SLF4J logging for Scala 2.12.

%prep
%autosetup -n pekko-%{version} -a 7 -p1
mkdir protobuf-v3
cp -p %{SOURCE1} actor/pom.xml
cp -p %{SOURCE2} protobuf-v3/pom.xml
cp -p %{SOURCE3} stream/pom.xml
cp -p %{SOURCE4} pki/pom.xml
cp -p %{SOURCE5} remote/pom.xml
cp -p %{SOURCE6} slf4j/pom.xml
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.pekko</groupId>
  <artifactId>pekko-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>actor</module>
    <module>protobuf-v3</module>
    <module>stream</module>
    <module>pki</module>
    <module>remote</module>
    <module>slf4j</module>
  </modules>
</project>
POM
%mvn_package :pekko-reactor __noinstall
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_remove_dep io.aeron: remote
rm -r remote/src/main/{scala,java}/org/apache/pekko/remote/artery/aeron

# Compile the same Scala 2.12 and JDK-specific source trees selected by sbt.
for dir in actor/src/main/{scala-2,scala-2.12,scala-jdk-9} \
    stream/src/main/{scala-2.12,scala-jdk-9} remote/src/main/scala-jdk-9; do
    cp -a "$dir/." "$(dirname "$dir")/scala/"
done
cp -a stream/src/main/java-jdk-9/. stream/src/main/java/

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler:2.12)')"
%pom_xpath_set -r "pom:dependency[pom:artifactId='scala-library']/pom:version" 2.12
# The logging adapter uses the classic SLF4J API shared with Flink.
%pom_xpath_set -r "pom:dependency[pom:artifactId='slf4j-api']/pom:version" any
for module in actor stream pki remote slf4j; do
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" "
        <configuration>
          <scalaVersion>$scala_version</scalaVersion>
          <scalaCompatVersion>2.12</scalaCompatVersion>
          <recompileMode>all</recompileMode>
          <jvmArgs><jvmArg>-Xmx2g</jvmArg><jvmArg>-Xss2m</jvmArg></jvmArgs>
        </configuration>
        <executions>
          <execution>
            <phase>process-resources</phase>
            <goals><goal>compile</goal></goals>
          </execution>
        </executions>"
done

# ActorSystem reads these manifest entries to check for mixed Pekko versions.
for module in actor protobuf-v3 stream pki remote slf4j; do
    name=pekko.${module//-/.}
    %pom_add_plugin :maven-jar-plugin "$module" "
        <configuration><archive><manifestEntries>
          <Automatic-Module-Name>$name</Automatic-Module-Name>
          <Implementation-Title>pekko-$module</Implementation-Title>
          <Implementation-Version>%{version}</Implementation-Version>
          <Implementation-Vendor-Id>org.apache.pekko</Implementation-Vendor-Id>
        </manifestEntries></archive></configuration>"
    meta=$module/src/main/resources/META-INF
    mkdir -p "$meta"
    license=legal/StandardLicense.txt
    notice=legal/PekkoNotice.txt
    if test -f legal/pekko-$module-jar-license.txt; then license=legal/pekko-$module-jar-license.txt; fi
    if test -f legal/pekko-$module-jar-notice.txt; then notice=legal/pekko-$module-jar-notice.txt; fi
    cp -p "$license" "$meta/LICENSE"
    cp -p "$notice" "$meta/NOTICE"
done
cp -p COPYING.protobuf protobuf-v3/src/main/resources/META-INF/

# Keep Pekko's private Protobuf API separate from application classes.
%pom_add_dep com.google.protobuf:protobuf-java protobuf-v3 '<optional>true</optional>'
%pom_add_plugin :maven-shade-plugin protobuf-v3 '
    <executions>
      <execution>
        <phase>package</phase>
        <goals><goal>shade</goal></goals>
        <configuration>
          <createDependencyReducedPom>false</createDependencyReducedPom>
          <relocations>
            <relocation>
              <pattern>com.google.protobuf</pattern>
              <shadedPattern>org.apache.pekko.protobufv3.internal</shadedPattern>
            </relocation>
          </relocations>
        </configuration>
      </execution>
    </executions>'

%build -p
# project/VersionGenerator.scala writes the actor runtime version in both forms.
echo 'pekko.version = "%{version}"' > actor/src/main/resources/version.conf
cat > actor/src/main/scala/org/apache/pekko/Version.scala <<'SCALA'
package org.apache.pekko
object Version {
  val current: String = "%{version}"
}
SCALA

# The build-time template parser uses the system Scala 2.13 combinators.
# All installed classes target the Scala 2.12 interface.
parser=$(xmvn-resolve org.scala-lang.modules:scala-parser-combinators_2.13)
mkdir -p target/codegen
scalac -classpath "$parser" -d target/codegen \
    sbt-boilerplate-%{boilerplate_version}/src/main/scala/spray/boilerplate/{TemplateParser,Generator}.scala
scala -classpath "target/codegen:$parser" -e '
    import java.nio.file.{Files, Paths}
    import spray.boilerplate.Generator
    args.foreach { file =>
        val output = Paths.get(file.replace("/boilerplate/", "/scala/").stripSuffix(".template"))
        Files.createDirectories(output.getParent)
        Files.writeString(output, Generator.generateFromTemplate(Files.readString(Paths.get(file)), 22))
    }' $(find actor/src/main/boilerplate stream/src/main/boilerplate -name '*.template')

# Follow project/Protobuf.scala when generating the wire format classes.
for module in stream remote; do
    src=$module/src/main/protobuf
    out=$module/src/main/java
    protoc -I"$src" --java_out="$out" "$src"/*.proto
    for file in "$src"/*.proto; do
        sed -i 's/com\.google\.protobuf/org.apache.pekko.protobufv3.internal/g' \
            "$out/org/apache/pekko/$module/$(basename "$file" .proto).java"
    done
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE COPYING.protobuf

%changelog
%autochangelog
