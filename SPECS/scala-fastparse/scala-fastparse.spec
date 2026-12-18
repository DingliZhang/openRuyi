# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-fastparse
Version:        3.1.1
Release:        %autorelease
Summary:        Parser combinators and Scala grammar for Scala
License:        MIT
URL:            https://github.com/com-lihaoyi/fastparse
VCS:            git:https://github.com/com-lihaoyi/fastparse.git
#!RemoteAsset:  sha256:7678b7db7b840ba30aae4040897a9b43000b63181eeaeb5b5e44477c9a5feefd
Source0:        https://codeload.github.com/com-lihaoyi/fastparse/tar.gz/refs/tags/%{version}#/scala-fastparse-%{version}.tar.gz
#!RemoteAsset:  sha256:40671070c6cfe9107bf314a92bc791d1181104e2b30cdc4452f067078acb22a3
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/fastparse_2.13/%{version}/fastparse_2.13-%{version}.pom
#!RemoteAsset:  sha256:b58ca5cd3225aea688e248f4f9085afc3a74453bf37b48b14606d50af1503014
Source2:        https://maven.aliyun.com/repository/central/com/lihaoyi/scalaparse_2.13/%{version}/scalaparse_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.lihaoyi:geny_2.13)
BuildRequires:  mvn(com.lihaoyi:sourcecode_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
FastParse provides composable parsers with source locations and error
traces. ScalaParse uses those combinators to parse Scala source code.

%prep
%autosetup -n fastparse-%{version}
mkdir -p fastparse-jvm/src/main/scala
cp -p %{SOURCE1} fastparse-jvm/pom.xml
mkdir -p scalaparse-jvm/src/main/scala
cp -p %{SOURCE2} scalaparse-jvm/pom.xml
cp -a fastparse/src/. fastparse-jvm/src/main/scala/
cp -a fastparse/src-2/. fastparse-jvm/src/main/scala/
cp -a fastparse/src-2.13/. fastparse-jvm/src/main/scala/
cp -a fastparse/src-jvm/. fastparse-jvm/src/main/scala/
cp -a scalaparse/src/. scalaparse-jvm/src/main/scala/

# Use the tuple sequencer generator from the upstream Mill definition.
sed -n '/^    val tuples = /,/^    """.stripMargin$/p' build.sc > Generate.scala
echo 'print(output)' >> Generate.scala
scala Generate.scala > fastparse-jvm/src/main/scala/fastparse/SequencerGen.scala

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.lihaoyi</groupId>
  <artifactId>scala-fastparse-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>fastparse-jvm</module>
    <module>scalaparse-jvm</module>
  </modules>
</project>
EOF
%mvn_package :scala-fastparse-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in fastparse-jvm scalaparse-jvm; do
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
