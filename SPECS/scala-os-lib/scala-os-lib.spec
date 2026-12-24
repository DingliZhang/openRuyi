# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-os-lib
Version:        0.11.10
Release:        %autorelease
Summary:        Scala library for files, processes and archives
License:        MIT
URL:            https://github.com/com-lihaoyi/os-lib
VCS:            git:https://github.com/com-lihaoyi/os-lib.git
#!RemoteAsset:  sha256:6ec550d18f805318d56e03a5e618ffdf9aa8aa083560ac07ef17625ac7065cbe
Source0:        https://codeload.github.com/com-lihaoyi/os-lib/tar.gz/refs/tags/%{version}#/scala-os-lib-%{version}.tar.gz
#!RemoteAsset:  sha256:f363750ccac4daf210839856c543930ef4ca0f844d170ef1511e6cad3256f5de
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/os-lib_2.13/%{version}/os-lib_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.lihaoyi:geny_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
OS-Lib supports paths, directories, files, external processes and archive
operations from Scala. It uses the system Ant ZIP implementation.

%prep
%autosetup -n os-lib-%{version}
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/scala
cp -a os/src/. src/main/scala/
cp -a os/src-2/. src/main/scala/
cp -a os/src-jvm/. src/main/scala/
# Acyclic only checks the source dependency graph.
%pom_xpath_remove "pom:dependency[starts-with(pom:artifactId,'acyclic_')]"
sed -i '/^import acyclic.skipped$/d' src/main/scala/{Path,Macros}.scala

# os-zip repackages the Ant ZIP classes. Use the public Ant APIs directly.
# Upstream's copy of PermissionUtils also exports the Unix file type mask.
%pom_change_dep com.lihaoyi:os-zip org.apache.ant:ant:any
sed -i -e 's/import os.{shaded_org_apache_tools_zip => apache}/import org.apache.tools.{zip => apache}/' \
       -e 's/apache.PermissionUtils.FILE_TYPE_FLAG/0xf000/' \
       -e 's/apache.PermissionUtils/org.apache.tools.ant.util.PermissionUtils/g' src/main/scala/ZipOps.scala

# Run the tuple conversion generator from the upstream Mill definition.
sed -n '/^    val conversions = for/,/^    }$/p' build.mill > Generate.scala
echo 'print(' >> Generate.scala
sed -n '/^      s"""package os$/,/^         |""".stripMargin,/p' build.mill | sed 's/stripMargin,$/stripMargin)/' >> Generate.scala
scala Generate.scala > src/main/scala/GeneratedTupleConversions.scala
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version"
%pom_add_plugin net.alchim31.maven:scala-maven-plugin . '
    <configuration><recompileMode>all</recompileMode></configuration>
    <executions>
        <execution>
            <phase>compile</phase>
            <goals><goal>compile</goal></goals>
        </execution>
    </executions>'

%files -f .mfiles
%doc Readme.adoc
%license LICENSE

%changelog
%autochangelog
