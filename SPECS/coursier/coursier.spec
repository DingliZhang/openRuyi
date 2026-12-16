# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           coursier
Version:        2.1.24
Release:        %autorelease
Summary:        Scala dependency resolver and JVM artifact cache
License:        Apache-2.0
URL:            https://github.com/coursier/coursier
VCS:            git:https://github.com/coursier/coursier.git
#!RemoteAsset:  sha256:17a7c6e190f78c6e355bbcb50d829a592a8498bf354a5e577b7a42f2fe74b42e
Source0:        https://codeload.github.com/coursier/coursier/tar.gz/refs/tags/v%{version}#/coursier-%{version}.tar.gz
#!RemoteAsset:  sha256:c58d75c3de6aa7f1abce757524370d43665f9e07e89f2141db21aabc9f83845e
Source1:        https://maven.aliyun.com/repository/central/io/get-coursier/cache-util/%{version}/cache-util-%{version}.pom
#!RemoteAsset:  sha256:e9f1b2344f6644bcce799b5378067cd83ac5e471bbb4730b5875ac6b03e0a4ad
Source2:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-proxy-setup/%{version}/coursier-proxy-setup-%{version}.pom
#!RemoteAsset:  sha256:031d71c5247c9740a42c6092277d4a4e42be9d30dd50a710080cc5dccd1b86cf
Source3:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-cache_2.13/%{version}/coursier-cache_2.13-%{version}.pom
#!RemoteAsset:  sha256:fb39125074854b8414e4b123ddaaa9785aa7805d2ecf64506f33a6bac1d1d7f0
Source4:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-core_2.13/%{version}/coursier-core_2.13-%{version}.pom
#!RemoteAsset:  sha256:92f95da530e85fe4b106c1e1641f6cd8004cd78b732669ba9cce4b30a7600845
Source5:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-env_2.13/%{version}/coursier-env_2.13-%{version}.pom
#!RemoteAsset:  sha256:8f0ab074b1f2f284925ad8fbe066b7ac9c34063780c37b2222923f55b1be530f
Source6:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-jvm_2.13/%{version}/coursier-jvm_2.13-%{version}.pom
#!RemoteAsset:  sha256:881cd14584616cdadc8f6d6c33a5c0d27f99ebb3abfbd8086f3f42db65b74d02
Source7:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-util_2.13/%{version}/coursier-util_2.13-%{version}.pom
#!RemoteAsset:  sha256:b0daf8e6c5d6712d87f170fb10943c980b108fde0ac84be3a47e1692cde84788
Source8:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier_2.13/%{version}/coursier_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Use the JVM implementations for directories and terminal access on Linux.
Patch2001:      2001-use-jvm-on-linux.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.plokhotnyuk.jsoniter-scala:jsoniter-scala-core_2.13)
BuildRequires:  mvn(com.github.plokhotnyuk.jsoniter-scala:jsoniter-scala-macros_2.13)
BuildRequires:  mvn(com.lihaoyi:fastparse_2.13)
BuildRequires:  mvn(dev.dirs:directories)
BuildRequires:  mvn(io.get-coursier:dependency_2.13)
BuildRequires:  mvn(io.github.alexarchambault:concurrent-reference-hash-map)
BuildRequires:  mvn(io.github.alexarchambault:data-class_2.13)
BuildRequires:  mvn(io.github.alexarchambault:is-terminal)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.jsoup:jsoup)
BuildRequires:  mvn(org.scala-lang.modules:scala-collection-compat_2.13)
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.13)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.virtuslab.scala-cli:config_2.13)

%description
Coursier resolves Maven and Ivy coordinates, downloads artifacts and
maintains a local cache. The JVM library includes the repository resolver,
proxy configuration, archive handling and JVM index support.

%prep
%autosetup -p1
cp -p %{SOURCE1} modules/cache-util/pom.xml
cp -p %{SOURCE2} modules/proxy-setup/pom.xml
mkdir -p modules/cache/src/main/scala
cp -p %{SOURCE3} modules/cache/pom.xml
mkdir -p modules/core/src/main/scala
cp -p %{SOURCE4} modules/core/pom.xml
cp -p %{SOURCE5} modules/env/pom.xml
cp -p %{SOURCE6} modules/jvm/pom.xml
mkdir -p modules/util/src/main/scala
cp -p %{SOURCE7} modules/util/pom.xml
mkdir -p modules/coursier/src/main/scala
cp -p %{SOURCE8} modules/coursier/pom.xml
cp -a modules/cache/shared/src/main/scala/. modules/cache/src/main/scala/
cp -a modules/cache/jvm/src/main/scala/. modules/cache/src/main/scala/
cp -a modules/core/shared/src/main/scala/. modules/core/src/main/scala/
cp -a modules/core/jvm/src/main/scala/. modules/core/src/main/scala/
cp -a modules/util/shared/src/main/scala/. modules/util/src/main/scala/
cp -a modules/util/jvm/src/main/scala/. modules/util/src/main/scala/
cp -a modules/coursier/shared/src/main/scala/. modules/coursier/src/main/scala/
cp -a modules/coursier/jvm/src/main/scala/. modules/coursier/src/main/scala/

# The published JVM cache embeds the Java path helpers.
cp -a modules/paths/src/main/java modules/cache/src/main/
mkdir -p modules/proxy-setup/src/main/java
cp -a modules/proxy-setup/src/coursier modules/proxy-setup/src/main/java/
%pom_add_dep dev.dirs:directories modules/cache
# Use distribution libraries in place of the upstream shaded dependencies.
%pom_add_dep com.lihaoyi:fastparse_2.13 modules/core
%pom_add_dep org.jsoup:jsoup modules/util
# Use the system archiver directly, without a Plexus container.
%pom_remove_dep :plexus-container-default modules/cache

# Windows console integration and the GraalVM native image are not used on Linux.
%pom_remove_dep :windows-jni-utils modules/cache modules/env
%pom_remove_dep :windows-ansi modules/cache
%pom_remove_dep :svm modules/cache modules/jvm
rm modules/jvm/src/main/java/coursier/jvm/{ExecveGraalvm,GraalvmErrnoExtras,GraalvmUnistdExtras}.java

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.get-coursier</groupId>
  <artifactId>coursier-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>modules/cache-util</module>
    <module>modules/proxy-setup</module>
    <module>modules/cache</module>
    <module>modules/core</module>
    <module>modules/env</module>
    <module>modules/jvm</module>
    <module>modules/util</module>
    <module>modules/coursier</module>
  </modules>
</project>
EOF
%mvn_package :coursier-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in modules/{util,core,cache,env,coursier,jvm}; do
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration>
            <recompileMode>all</recompileMode>
            <args><arg>-Ymacro-annotations</arg></args>
        </configuration>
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
