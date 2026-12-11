# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           modulemaker-maven-plugin
Version:        1.11
Release:        %autorelease
Summary:        Maven plugin for generating Java module descriptors
License:        Apache-2.0
URL:            https://github.com/raphw/modulemaker-maven-plugin
#!RemoteAsset:  sha256:21e4345b6273d20cedc8afffd5c1987d8c5f732bc81b7a5f095023bdf05d6b00
Source0:        https://maven.aliyun.com/repository/central/codes/rafael/modulemaker/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:e212d74e3b0734238617531d1a55ad8df74c2da18a0da6a10d3fa7a9c574fc9c
Source1:        https://maven.aliyun.com/repository/central/codes/rafael/modulemaker/%{name}/%{version}/%{name}-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.ow2.asm:asm:9.10.1)
BuildRequires:  unzip

%description
Module Maker generates module-info.class files and can inject a module
descriptor into an ordinary or multi-release JAR.

%prep
%autosetup -c -T
install -d src/main/java
unzip -q %{SOURCE0} 'codes/*' -d src/main/java
cp -p %{SOURCE1} pom.xml
# Build the published plugin goals without the release and signing plugins.
%pom_xpath_remove pom:project/pom:build
%pom_xpath_remove pom:project/pom:profiles
%pom_xpath_set pom:project/pom:properties/pom:version.asm 9.10.1
install -Dpm 0644 %{SOURCE2} src/main/resources/META-INF/LICENSE

%check
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml > target/plugin.xml
grep -F '<goal>make-module</goal>' target/plugin.xml
grep -F '<goal>inject-module</goal>' target/plugin.xml

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
