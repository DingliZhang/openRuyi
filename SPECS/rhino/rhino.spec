# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rhino
Version:        1.9.3
Release:        %autorelease
Summary:        JavaScript implementation written in Java
License:        MPL-2.0
URL:            https://github.com/mozilla/rhino
VCS:            git:https://github.com/mozilla/rhino.git
#!RemoteAsset:  sha256:5bcac126be83c255f5d46c804b2f6dd9bf1f543f4646aee21421170d0d50f9d7
Source0:        https://codeload.github.com/mozilla/rhino/tar.gz/refs/tags/Rhino1_9_3_Release#/rhino-%{version}.tar.gz
#!RemoteAsset:  sha256:7ed5ed112af767d5f52f50d2c35cb9650856bbb7618223bdc814dd174b3deaf2
Source1:        https://maven.aliyun.com/repository/central/org/mozilla/rhino/%{version}/rhino-%{version}.pom
#!RemoteAsset:  sha256:137c598f22f93b471b8bf0df550165478853bbf1d0ced7011e89062f22e65e47
Source2:        https://maven.aliyun.com/repository/central/org/mozilla/rhino-xml/%{version}/rhino-xml-%{version}.pom
#!RemoteAsset:  sha256:dff0adcee7946edcd6ab20ff71c0d0963a662ae8e054058b28bdc48577c1bfc8
Source3:        https://maven.aliyun.com/repository/central/org/mozilla/rhino-tools/%{version}/rhino-tools-%{version}.pom
#!RemoteAsset:  sha256:9ce550ba53bf86ed0282fecf6fc3c4780b50a79169d973002352b62bd78b0744
Source4:        https://maven.aliyun.com/repository/central/org/mozilla/rhino-engine/%{version}/rhino-engine-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Rhino provides an ECMAScript interpreter and compiler, shell, tools
and APIs used to embed JavaScript in Java applications.

%prep
%autosetup -n rhino-Rhino1_9_3_Release

# Build the four Java modules from the release tag. Keep the JPMS descriptors.
rm -rf gradle/wrapper
cp -p %{SOURCE1} rhino/pom.xml
cp -p %{SOURCE2} rhino-xml/pom.xml
cp -p %{SOURCE3} rhino-tools/pom.xml
cp -p %{SOURCE4} rhino-engine/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.mozilla</groupId>
  <artifactId>rhino-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>rhino</module>
    <module>rhino-xml</module>
    <module>rhino-tools</module>
    <module>rhino-engine</module>
  </modules>
</project>
EOF
%mvn_package :rhino-reactor __noinstall
# The Gradle POMs mark the core dependency as runtime-only.
%pom_xpath_set "pom:dependency[pom:artifactId='rhino']/pom:scope" compile rhino-xml rhino-tools rhino-engine

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt NOTICE-tools.txt

%changelog
%autochangelog
