# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-jsoniter
Version:        2.45.0
Release:        %autorelease
Summary:        JSON encoders, decoders and Scala macros
License:        MIT
URL:            https://github.com/plokhotnyuk/jsoniter-scala
VCS:            git:https://github.com/plokhotnyuk/jsoniter-scala.git
#!RemoteAsset:  sha256:d5898de180dc21666bb792edc9cb5d500a03e7943cdf690414922056069febe1
Source0:        https://codeload.github.com/plokhotnyuk/jsoniter-scala/tar.gz/refs/tags/v%{version}#/scala-jsoniter-%{version}.tar.gz
#!RemoteAsset:  sha256:cb06eb190363ef41c0c38c2bbdf9149d17a300a0bb968a04a3cfadbe05417ff8
Source1:        https://maven.aliyun.com/repository/central/com/github/plokhotnyuk/jsoniter-scala/jsoniter-scala-core_2.13/%{version}/jsoniter-scala-core_2.13-%{version}.pom
#!RemoteAsset:  sha256:be4385147550f81719b41cf9f25f4bcd339ecb1bf47b5cbf04a7bc6ad8b7a047
Source2:        https://maven.aliyun.com/repository/central/com/github/plokhotnyuk/jsoniter-scala/jsoniter-scala-macros_2.13/%{version}/jsoniter-scala-macros_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
Jsoniter Scala reads and writes JSON using generated codecs. This package
includes the common runtime and the macros that derive codecs for Scala types.

%prep
%autosetup -n jsoniter-scala-%{version}
mkdir -p core-jvm/src/main/scala
cp -p %{SOURCE1} core-jvm/pom.xml
cp -a jsoniter-scala-core/jvm/src/main/java core-jvm/src/main/
mkdir -p macros-jvm/src/main/scala
cp -p %{SOURCE2} macros-jvm/pom.xml
cp -a jsoniter-scala-core/shared/src/main/scala/. core-jvm/src/main/scala/
cp -a jsoniter-scala-core/jvm-native/src/main/scala/. core-jvm/src/main/scala/
cp -a jsoniter-scala-macros/shared/src/main/scala-2/. macros-jvm/src/main/scala/

%pom_xpath_remove "pom:dependency[pom:scope='test']" core-jvm macros-jvm

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.github.plokhotnyuk.jsoniter-scala</groupId>
  <artifactId>scala-jsoniter-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>core-jvm</module>
    <module>macros-jvm</module>
  </modules>
</project>
EOF
%mvn_package :scala-jsoniter-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in core-jvm macros-jvm; do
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
