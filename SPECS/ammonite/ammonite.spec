# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The compiler bridge and the public coordinates use the full Scala version.
%global scala_version 2.13.18

Name:           ammonite
Version:        3.0.9
Release:        %autorelease
Summary:        Scala REPL and script runner for Spark Connect
License:        MIT AND BSD-3-Clause
URL:            https://github.com/com-lihaoyi/Ammonite
VCS:            git:https://github.com/com-lihaoyi/Ammonite.git
#!RemoteAsset:  sha256:fea5ff63bee2baa0cd3badb7fbb5ab0c4275f43e88ac9250e99f92e27f654a5f
Source0:        https://codeload.github.com/com-lihaoyi/Ammonite/tar.gz/refs/tags/%{version}#/ammonite-%{version}.tar.gz
#!RemoteAsset:  sha256:f8e42e334e4da0c8b6153fdd712a31e63064d06aa9dcea705751690bef03d3a8
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-compiler-interface_%{scala_version}/%{version}/ammonite-compiler-interface_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:69cfa2145505fb9151a8cf3bf2aada773c22b23ded3549b0e99debf676079d45
Source2:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-compiler_%{scala_version}/%{version}/ammonite-compiler_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:478e92d6a0af0d3bd9be5d35ab5f4fa492e0fc76019eb78c57536fdd341f98fc
Source3:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-interp-api_%{scala_version}/%{version}/ammonite-interp-api_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:24fde4f995e8dd614685e9f69270191f85748be26930aa2203ed62989122ba09
Source4:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-interp_%{scala_version}/%{version}/ammonite-interp_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:970e514bd7f5d087ab60b7b1ac65e0338c157f257236471b65b09d9b395a7d0d
Source5:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-repl-api_%{scala_version}/%{version}/ammonite-repl-api_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:1d5c94a19e68bfc3b2e06ec8f7ef41d88acb5cde9cce8b16652ec31888809379
Source6:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-repl_%{scala_version}/%{version}/ammonite-repl_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:1d7e3f6471f118fde060f998d977fa9e74efa587ce4bed84b75be986e196ed53
Source7:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-runtime_%{scala_version}/%{version}/ammonite-runtime_%{scala_version}-%{version}.pom
#!RemoteAsset:  sha256:ac3f0ba227ce0aaa74ec7ef0b644378c842952065edccb6dda5bb6617211809e
Source8:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-terminal_2.13/%{version}/ammonite-terminal_2.13-%{version}.pom
#!RemoteAsset:  sha256:4ceba0a577c28374cc910346042bd85719b61c49119915e9dc987bda92f520ab
Source9:        https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite-util_2.13/%{version}/ammonite-util_2.13-%{version}.pom
#!RemoteAsset:  sha256:f49fb6326ba12557cdeae64df7f9c63d577094ff0c49dc58378bd0a186711c65
Source10:       https://maven.aliyun.com/repository/central/com/lihaoyi/ammonite_%{scala_version}/%{version}/ammonite_%{scala_version}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Build the REPL and script runner without the standalone BSP server.
Patch2001:      2001-disable-standalone-bsp-server.patch
# Use JavaParser's current token range API for Java source highlighting.
Patch2002:      2002-use-javaparser-token-range.patch
# Preserve completion bounds with JLine 4.
Patch2003:      2003-pass-raw-word-bounds-to-jline.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(com.lihaoyi:fansi_2.13)
BuildRequires:  mvn(com.lihaoyi:fastparse_2.13)
BuildRequires:  mvn(com.lihaoyi:geny_2.13)
BuildRequires:  mvn(com.lihaoyi:mainargs_2.13)
BuildRequires:  mvn(com.lihaoyi:os-lib_2.13)
BuildRequires:  mvn(com.lihaoyi:pprint_2.13)
BuildRequires:  mvn(com.lihaoyi:requests_2.13)
BuildRequires:  mvn(com.lihaoyi:scalaparse_2.13)
BuildRequires:  mvn(com.lihaoyi:sourcecode_2.13)
BuildRequires:  mvn(com.lihaoyi:upickle_2.13)
BuildRequires:  mvn(io.get-coursier:class-path-util_2.13)
BuildRequires:  mvn(io.get-coursier:dependency-interface_2.13)
BuildRequires:  mvn(io.get-coursier:interface)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jline:jline-terminal-jni)
BuildRequires:  mvn(org.scala-lang.modules:scala-collection-compat_2.13)
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler) = %{scala_version}
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.tpolecat:typename_2.13)
Requires:       mvn(org.scala-lang:scala-compiler) = %{scala_version}

%description
Ammonite provides an interactive Scala shell, a compiler bridge and a
script interpreter. These libraries include the terminal front end and Ivy
dependency resolution. The standalone BSP server is omitted.

%prep
%autosetup -p1 -n Ammonite-%{version}
cp -p %{SOURCE1} amm/compiler/interface/pom.xml
cp -p %{SOURCE2} amm/compiler/pom.xml
cp -p %{SOURCE3} amm/interp/api/pom.xml
cp -p %{SOURCE4} amm/interp/pom.xml
cp -p %{SOURCE5} amm/repl/api/pom.xml
cp -p %{SOURCE6} amm/repl/pom.xml
cp -p %{SOURCE7} amm/runtime/pom.xml
cp -p %{SOURCE8} terminal/pom.xml
cp -p %{SOURCE9} amm/util/pom.xml
cp -p %{SOURCE10} amm/pom.xml

# Both Java runtime exporters carry this BSD notice.
sed -n '2,/^ \*\//{ /^ \*\//!p; }' amm/util/src/main/java/io/github/retronym/java9rtexport/Export.java > LICENSE-java9rtexport

# The standalone build server is the only consumer of SemanticDB.
rm -r amm/interp/src/main/scala/ammonite/interp/script
%pom_remove_dep :bsp4j amm/interp
%pom_remove_dep :semanticdb-shared_2.13 amm/interp
%pom_change_dep :jline-terminal-jna :jline-terminal-jni:any amm/repl

# Use the Scala 2.13.12+ source selection from customSourceDirs in build.mill.
cp -a amm/compiler/src/main/scala-{2,2.13,2.13.12+,2.12.10-2.13.1+} amm/compiler/src/main/scala/
cp -a amm/repl/api/src/main/scala-{2,2.13-or-3} amm/repl/api/src/main/scala/
cp -a amm/repl/src/main/scala-2 amm/repl/src/main/scala/

# Run the upstream constants generator without the Mill task wrapper.
sed -n '/^val bspVersion = /p; /^def generateConstantsFile(/,/^  """$/p' build.mill |
    sed 's/version: String = buildVersion/version: String/; s/)(implicit ctx: mill.api.TaskCtx.Dest) = {/): Unit = {/' > Generate.scala
cat >> Generate.scala <<'EOF'
  print(versionTxt)
}
generateConstantsFile(args(0), bspVersion = bspVersion)
EOF
scala Generate.scala %{version} > amm/repl/api/src/main/scala/Constants.scala

# Defaults.alreadyLoadedDependencies reads the resolved API coordinates.
# Use the installed RPM versions in the format produced by generateDependenciesFile.
mkdir -p amm/{interp,repl}/api/src/main/resources
write_dependencies() {
    for dep in "$@"; do
        v=$(rpm -q --qf '%%{VERSION}' --whatprovides "mvn($dep)")
        echo "$dep:$v"
    done
}
write_dependencies com.lihaoyi:geny_2.13 com.lihaoyi:mainargs_2.13 \
    org.scala-lang:scala-library org.scala-lang:scala-reflect \
    > amm/repl/api/src/main/resources/amm-dependencies.txt
write_dependencies io.get-coursier:interface org.scala-lang:scala-library \
    > amm/interp/api/src/main/resources/amm-interp-api-dependencies.txt

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.lihaoyi</groupId>
  <artifactId>ammonite-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>amm/compiler/interface</module>
    <module>amm/compiler</module>
    <module>amm/interp/api</module>
    <module>amm/interp</module>
    <module>amm/repl/api</module>
    <module>amm/repl</module>
    <module>amm/runtime</module>
    <module>terminal</module>
    <module>amm/util</module>
    <module>amm</module>
  </modules>
</project>
EOF
%mvn_package :ammonite-reactor __noinstall

for module in amm/{compiler/interface,compiler,interp/api,interp,repl/api,repl,runtime,util} terminal amm; do
    %pom_remove_dep :acyclic_%{scala_version} "$module"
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
%doc readme.md
%license LICENSE LICENSE-java9rtexport

%changelog
%autochangelog
