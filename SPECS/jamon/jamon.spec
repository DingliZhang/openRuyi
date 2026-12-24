# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global runtime_version 2.4.1
%global api_version 2.3.1

Name:           jamon
Version:        2.4.2
Release:        %autorelease
Summary:        Java template engine and Maven plugin
License:        MPL-2.0
URL:            https://www.jamon.org/
VCS:            svn:https://svn.code.sf.net/p/jamon/code/trunk/jamon
# Fedora archives of upstream SVN exports from
# https://svn.code.sf.net/p/jamon/code/releases/<module>/<module>-<version>
#!RemoteAsset:  sha256:b1c4791d170c7b2df0e4d1278d5090f534e5802b38b0b330dbbbefd5ee6902d5
Source0:        https://src.fedoraproject.org/repo/pkgs/rpms/jamon-maven-plugin/jamon-maven-plugin-%{version}.tar.xz/md5/ecd2f5bad9cae5df28a414813d663ca1/jamon-maven-plugin-%{version}.tar.xz
#!RemoteAsset:  sha256:f56e8980b6a7631eb9881cc1d9836d3f1fcc6c1fc68301f82f1e1741bead23ee
Source1:        https://src.fedoraproject.org/repo/pkgs/rpms/jamon-processor/jamon-processor-%{version}.tar.xz/md5/039b0f7062007a50d4e332b321ac3dbe/jamon-processor-%{version}.tar.xz
#!RemoteAsset:  sha256:b7ee6cdc71a3d1e85800b9d97c034ee07eefdbeaecc767d332d710ab042ab337
Source2:        https://src.fedoraproject.org/repo/pkgs/rpms/jamon-runtime/jamon-runtime-%{runtime_version}.tar.xz/md5/7c38173d7b80f14cc519d0eb550466d9/jamon-runtime-%{runtime_version}.tar.xz
#!RemoteAsset:  sha256:8dbf6f8af59571ab03818bfd8197f768681f5c389180c43fe28fafd0d4d986bb
Source3:        https://src.fedoraproject.org/repo/pkgs/rpms/jamon-nodegen-plugin/jamon-nodegen-plugin-%{runtime_version}.tar.xz/md5/a425e59c82c111b45867f71d00d1fd58/jamon-nodegen-plugin-%{runtime_version}.tar.xz
#!RemoteAsset:  sha256:f6099c3660c395e81c7fd99f084780fd6c0a346a41513fa70b0eabfe35d81636
Source4:        https://src.fedoraproject.org/repo/pkgs/rpms/jamon-api/jamon-api-%{api_version}.tar.xz/md5/0e938ac1e0bf41b62e1d12dadc004416/jamon-api-%{api_version}.tar.xz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-compiler-api)

%description
Jamon translates templates into Java source code. The generated classes
use the Jamon runtime to render output.

%global plugin_version %{version}

%package runtime
Version:        %{runtime_version}
Summary:        Runtime support for Jamon templates

%description runtime
Classes for rendering templates compiled by the Jamon processor.

%package maven-plugin
Summary:        Jamon template processor and Maven plugin

%description maven-plugin
The Maven plugin generates Java source files from Jamon templates using
the Jamon processor and its API.

%prep
%setup -q -c -a 1 -a 2 -a 3 -a 4
mv jamon-maven-plugin-%{plugin_version} jamon-maven-plugin
mv jamon-processor-%{plugin_version} jamon-processor
mv jamon-runtime-%{runtime_version} jamon-runtime
mv jamon-nodegen-plugin-%{runtime_version} jamon-nodegen-plugin
mv jamon-api-%{api_version} jamon-api

# Generate the processor's syntax tree with the upstream node generator.
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.jamon</groupId>
  <artifactId>jamon-reactor</artifactId>
  <version>%{plugin_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>jamon-runtime</module>
    <module>jamon-api</module>
    <module>jamon-nodegen-plugin</module>
    <module>jamon-processor</module>
    <module>jamon-maven-plugin</module>
  </modules>
</project>
POM
%pom_remove_parent jamon-*
%pom_xpath_inject pom:project '<groupId>org.jamon</groupId>' jamon-*
%pom_remove_dep junit:junit jamon-runtime jamon-nodegen-plugin jamon-processor jamon-maven-plugin
%pom_remove_dep com.google.guava:guava jamon-processor
%pom_remove_plugin :maven-invoker-plugin jamon-maven-plugin
%pom_xpath_remove pom:reporting jamon-runtime jamon-maven-plugin

# Maven Plugin Tools cannot infer a prefix from jamon-nodegen-plugin.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-plugin-plugin']" \
    '<configuration><goalPrefix>jamon-nodegen</goalPrefix></configuration>' jamon-nodegen-plugin

# Maven 3 provides MavenProject in maven-core.
%pom_change_dep org.apache.maven:maven-project :maven-core:any:provided jamon-nodegen-plugin jamon-maven-plugin
%pom_change_dep org.apache.maven:maven-plugin-api ::any:provided jamon-nodegen-plugin jamon-maven-plugin

%mvn_package :jamon-reactor __noinstall
%mvn_package :jamon-nodegen-plugin __noinstall
%mvn_package :jamon-runtime runtime
%mvn_package :jamon-api maven-plugin
%mvn_package :jamon-processor maven-plugin
%mvn_package :jamon-maven-plugin maven-plugin

%files runtime -f .mfiles-runtime
%license jamon-runtime/LICENSE

%files maven-plugin -f .mfiles-maven-plugin
%license jamon-maven-plugin/LICENSE

%changelog
%autochangelog
