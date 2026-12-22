# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           coursier
Version:        2.1.27
Release:        %autorelease
Summary:        Scala dependency resolver and JVM artifact cache
License:        Apache-2.0
URL:            https://github.com/coursier/coursier
VCS:            git:https://github.com/coursier/coursier.git
#!RemoteAsset:  sha256:cfb7224bbb6c6e8a324fd0da395dfe8c2058aa7a4f3bc46b99773825b2b54f90
Source0:        https://codeload.github.com/coursier/coursier/tar.gz/refs/tags/v%{version}#/coursier-%{version}.tar.gz
#!RemoteAsset:  sha256:22e4e1d67065e98912b7bfab76c76e1621dd3d329022eeb4e7c39b7fd3cd8b95
Source1:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-paths/%{version}/coursier-paths-%{version}.pom
#!RemoteAsset:  sha256:12f2f1d8a5529f6e152e5a53c37310d064eadc99d5aff4574ca33bfb5020d52e
Source2:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-exec/%{version}/coursier-exec-%{version}.pom
#!RemoteAsset:  sha256:5e73bdef8e6023251b1c12638cf951f3284dbce898e79022b75253e7073bae47
Source3:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-cache_2.13/%{version}/coursier-cache_2.13-%{version}.pom
#!RemoteAsset:  sha256:f75ca35bb3833267f9981dd5d0919a5635d7cacfb60ba9874d7cf9967d600136
Source4:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-core_2.13/%{version}/coursier-core_2.13-%{version}.pom
#!RemoteAsset:  sha256:1a05ba65c362edcded4df21bd0fd2e3fda5345d853ffd053ec05fae4d5534dab
Source5:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-env_2.13/%{version}/coursier-env_2.13-%{version}.pom
#!RemoteAsset:  sha256:6cda39325a6ae12ef5d9eae1587708dce3ffcaeaa333cd04c8fd0101c77d1570
Source6:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-jvm_2.13/%{version}/coursier-jvm_2.13-%{version}.pom
#!RemoteAsset:  sha256:f9beac68951c36a1e2bd9c183204cfaec55f25030ff070a90af7886102164430
Source7:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-util_2.13/%{version}/coursier-util_2.13-%{version}.pom
#!RemoteAsset:  sha256:d42db19f9fc244e7ec2a37a6bce1bd74ccf31d62dc5676a5d35006fe0262d8ae
Source8:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier_2.13/%{version}/coursier_2.13-%{version}.pom
#!RemoteAsset:  sha256:a35722bf8d360dc2582fb335f39668f8bb46e7ecfc300ec0947f16b23c22ac23
Source9:        https://maven.aliyun.com/repository/central/io/get-coursier/coursier-archive-cache_2.13/%{version}/coursier-archive-cache_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Use the JVM implementations for directories and terminal access on Linux.
Patch2001:      2001-use-jvm-on-linux.patch
# Read Zstandard archives using the system zstd-jni library.
Patch2002:      2002-use-system-zstd-stream.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.plokhotnyuk.jsoniter-scala:jsoniter-scala-core_2.13)
BuildRequires:  mvn(com.github.plokhotnyuk.jsoniter-scala:jsoniter-scala-macros_2.13)
BuildRequires:  mvn(com.lihaoyi:fastparse_2.13)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(dev.dirs:directories)
BuildRequires:  mvn(io.get-coursier:dependency_2.13)
BuildRequires:  mvn(io.get-coursier:versions_2.13)
BuildRequires:  mvn(io.github.alexarchambault:concurrent-reference-hash-map)
BuildRequires:  mvn(io.github.alexarchambault:data-class_2.13)
BuildRequires:  mvn(io.github.alexarchambault:is-terminal)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.tika:tika-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4)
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
cp -p %{SOURCE1} modules/paths/pom.xml
cp -p %{SOURCE2} modules/exec/pom.xml
cp -p %{SOURCE3} modules/cache/pom.xml
cp -p %{SOURCE4} modules/core/pom.xml
cp -p %{SOURCE5} modules/env/pom.xml
cp -p %{SOURCE6} modules/jvm/pom.xml
cp -p %{SOURCE7} modules/util/pom.xml
cp -p %{SOURCE8} modules/coursier/pom.xml
cp -p %{SOURCE9} modules/archive-cache/pom.xml

# Assemble the shared and JVM source sets for the installed Scala line.
for module in cache core util coursier; do
    dst=modules/$module/src/main
    mkdir -p "$dst/scala"
    for dir in modules/$module/{shared,jvm}/src/main/{scala,scala-2,scala-2.13}; do
        if test -d "$dir"; then
            cp -a "$dir"/. "$dst/scala/"
        fi
    done
done
cp -a modules/coursier/jvm/src/main/java modules/coursier/src/main/
install -Dpm 0644 modules/cache/jvm/src/main/java/coursier/cache/internal/SigWinch.java \
    modules/cache/src/main/java/coursier/cache/internal/SigWinch.java
mkdir -p modules/exec/src/main/java/coursier/exec
cp -p modules/exec/src/coursier/exec/*.java modules/exec/src/main/java/coursier/exec/

# The Linux JVM uses JNA for libc and the standard directory provider.
%pom_add_dep dev.dirs:directories modules/paths
%pom_remove_dep :windows-jni-utils modules/paths modules/env
%pom_remove_dep :native-terminal modules/cache
%pom_remove_dep :svm modules/cache modules/jvm modules/exec
# Resolve the library built for the same Scala ABI as Coursier.
%pom_change_dep org.virtuslab.scala-cli:config_3 org.virtuslab.scala-cli:config_2.13:any modules/cache
%pom_add_dep com.lihaoyi:fastparse_2.13 modules/core modules/coursier
%pom_add_dep org.jsoup:jsoup modules/util
%pom_remove_dep :plexus-container-default modules/archive-cache
%pom_change_dep org.codehaus.plexus:plexus-utils ::4 modules/archive-cache
%pom_add_dep org.apache.commons:commons-compress modules/archive-cache
%pom_add_dep commons-io:commons-io modules/archive-cache

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.get-coursier</groupId>
  <artifactId>coursier-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>modules/paths</module>
    <module>modules/exec</module>
    <module>modules/cache</module>
    <module>modules/core</module>
    <module>modules/env</module>
    <module>modules/jvm</module>
    <module>modules/util</module>
    <module>modules/coursier</module>
    <module>modules/archive-cache</module>
  </modules>
</project>
EOF
%mvn_package :coursier-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in modules/{util,core,cache,env,coursier,jvm,archive-cache}; do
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
