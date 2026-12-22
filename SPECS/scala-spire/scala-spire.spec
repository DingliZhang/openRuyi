# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-spire
Version:        0.18.0
Release:        %autorelease
Summary:        Numerical abstractions for Scala
License:        MIT
URL:            https://typelevel.org/spire/
VCS:            git:https://github.com/typelevel/spire.git
#!RemoteAsset:  sha256:6d204dd6ea23f97fc311e1faba6f81e882eee5134adbe391b5a21987165af3b8
Source0:        https://codeload.github.com/typelevel/spire/tar.gz/refs/tags/v%{version}#/spire-v%{version}.tar.gz
#!RemoteAsset:  sha256:5478f0a2113562b2b3f5ed7cb9ed26430809cab7be3fa59140948fa35a8ae308
Source1:        https://maven.aliyun.com/repository/central/org/typelevel/spire-macros_2.13/%{version}/spire-macros_2.13-%{version}.pom
#!RemoteAsset:  sha256:d6c34be338cb59d695cbc9cf50d11a7badbdffe4f928dccdced1b603a4253607
Source2:        https://maven.aliyun.com/repository/central/org/typelevel/spire-util_2.13/%{version}/spire-util_2.13-%{version}.pom
#!RemoteAsset:  sha256:844d79454f2620d04ce83f9996da1881a3d26e4110d3c8414c1e897bbc21c181
Source3:        https://maven.aliyun.com/repository/central/org/typelevel/spire-platform_2.13/%{version}/spire-platform_2.13-%{version}.pom
#!RemoteAsset:  sha256:533b61e7d865d1b53099f00f3b534ae2c9b57c1fbb57ed1c6f86eafb1eaf7e9a
Source4:        https://maven.aliyun.com/repository/central/org/typelevel/spire_2.13/%{version}/spire_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.typelevel:algebra_2.13)

%description
Spire provides mathematical type classes and numeric types for Scala
programs. It includes generic operations on scalars, vectors, tuples
and other algebraic structures.

%prep
%autosetup -n spire-%{version}
cp -p %{SOURCE1} macros/pom.xml
cp -p %{SOURCE2} util/pom.xml
cp -p %{SOURCE3} platform/pom.xml
cp -p %{SOURCE4} core/pom.xml
mkdir -p macros/src/main/scala
for module in macros util core; do
    cp -a "$module/src/main/scala-2/." "$module/src/main/scala/"
done
cp -a platform/jvm/src platform/
%pom_xpath_remove "pom:dependency[pom:scope='test']" macros

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.typelevel</groupId>
  <artifactId>scala-spire-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>macros</module>
    <module>util</module>
    <module>platform</module>
    <module>core</module>
  </modules>
</project>
EOF
%mvn_package :scala-spire-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in macros util platform core; do
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration>
            <recompileMode>all</recompileMode>
            <args><arg>-language:experimental.macros</arg></args>
        </configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%build -p
# Generate the tuple instances with the Scala generator used by build.sbt.
mkdir codegen
scalac -d codegen project/GenProductTypes.scala
scala -cp codegen -e '
  import java.nio.file.{Files, Paths}
  val out = Paths.get("core/src/main/scala/spire/std/tuples.scala")
  Files.createDirectories(out.getParent)
  Files.writeString(out, ProductTypes.algebraProductTypes)
'

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
