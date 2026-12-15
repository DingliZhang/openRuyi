# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-cli-config
Version:        1.1.3
Release:        %autorelease
Summary:        Scala CLI configuration library
License:        Apache-2.0
URL:            https://github.com/VirtusLab/scala-cli
VCS:            git:https://github.com/VirtusLab/scala-cli.git
#!RemoteAsset:  sha256:c3aba1c0b7da1b3cc5514265dc4b3f0910d36707a948b88dcf7b0677acaf2900
Source0:        https://codeload.github.com/VirtusLab/scala-cli/tar.gz/refs/tags/v%{version}#/scala-cli-config-%{version}.tar.gz
#!RemoteAsset:  sha256:4ca54f75671284b87f0add586de82afb45a2911bc64596db2ce794ee6c0c1910
Source1:        https://maven.aliyun.com/repository/central/org/virtuslab/scala-cli/specification-level_2.13/%{version}/specification-level_2.13-%{version}.pom
#!RemoteAsset:  sha256:7596e9313e71dd1296ebbf1d8a230c8aacad80747d963d0f0b64204e831d10e7
Source2:        https://maven.aliyun.com/repository/central/org/virtuslab/scala-cli/config_2.13/%{version}/config_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.plokhotnyuk.jsoniter-scala:jsoniter-scala-core_2.13)
BuildRequires:  mvn(com.github.plokhotnyuk.jsoniter-scala:jsoniter-scala-macros_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
The configuration library reads and writes Scala CLI configuration files.
It includes the specification levels and repository credentials used by
Coursier when resolving Scala dependencies.

%prep
%autosetup -n scala-cli-%{version}
mkdir -p specification-level/src/main/scala
cp -p %{SOURCE1} specification-level/pom.xml
mkdir -p config/src/main/scala
cp -p %{SOURCE2} config/pom.xml
cp -a modules/specification-level/src/main/scala/. specification-level/src/main/scala/
cp -a modules/config/src/main/scala/. config/src/main/scala/
cp -a modules/config/src/main/scala-2.13/. config/src/main/scala/

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.virtuslab.scala-cli</groupId>
  <artifactId>scala-cli-config-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>specification-level</module>
    <module>config</module>
  </modules>
</project>
EOF
%mvn_package :scala-cli-config-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in specification-level config; do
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
