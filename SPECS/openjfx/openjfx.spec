# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global build_number 1

Name:           openjfx
Version:        27.0.1.1
Release:        %autorelease
Summary:        OpenJFX Java platform modules
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://openjfx.io/
VCS:            git:https://github.com/openjdk/jfx27u.git
#!RemoteAsset:  sha256:e6e6f8fe5132109be60b65cb39e7c55603fa751f14ffd037b41417e08a5e49d5
Source0:        https://codeload.github.com/openjdk/jfx27u/tar.gz/refs/tags/%{version}+%{build_number}#/jfx27u-%{version}+%{build_number}.tar.gz
#!RemoteAsset:  sha256:e3af758bdb4eb00cb05b81a609a43944cfd42f46ce911627e36e6e47f01ab7e2
Source1:        https://maven.aliyun.com/repository/central/org/openjfx/javafx/%{version}/javafx-%{version}.pom
#!RemoteAsset:  sha256:3f6b947b995f551ecd387c72212ad8f3922befd65a381a80b038609a1c775a04
Source2:        https://maven.aliyun.com/repository/central/org/openjfx/javafx-base/%{version}/javafx-base-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=25
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
OpenJFX provides Java libraries for building client applications.

%package base
Summary:        JavaFX properties, bindings, collections and events

%description base
The javafx.base module supplies observable collections, properties, data
binding, events and utility types without the native graphics toolkit.

%prep
%autosetup -n jfx27u-%{version}-%{build_number}
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} modules/javafx.base/pom.xml
%pom_xpath_inject pom:project '<modules><module>modules/javafx.base</module></modules>'
%mvn_package org.openjfx: base
pushd modules/javafx.base
%pom_xpath_inject pom:parent '<relativePath>../../pom.xml</relativePath>'
# The OpenJFX Maven wrapper delegates to a platform-specific artifact.
# Build the pure Java classes directly in the unclassified artifact.
%pom_remove_dep org.openjfx:javafx-base
# Mirror the upstream processVersionInfo and javafx.properties tasks.
mkdir -p src/main/java/com/sun/javafx/runtime build/module-lib
sed -e 's/@BUILD_TIMESTAMP@//g' \
    -e 's/@HUDSON_JOB_NAME@/openRuyi/g' \
    -e 's/@HUDSON_BUILD_NUMBER@/%{build_number}/g' \
    -e 's/@RELEASE_SUFFIX@//g' \
    -e 's/@RELEASE_VERSION_SHORT@/%{version}/g' \
    -e 's/@RELEASE_VERSION_LONG@/%{version}+%{build_number}/g' \
    src/main/version-info/VersionInfo.java > src/main/java/com/sun/javafx/runtime/VersionInfo.java
cat > build/module-lib/javafx.properties <<'PROPERTIES'
javafx.version=%{version}
javafx.runtime.version=%{version}+%{build_number}
javafx.runtime.build=%{build_number}
PROPERTIES
popd

%files base -f .mfiles-base
%doc README.md
%license LICENSE ADDITIONAL_LICENSE_INFO ASSEMBLY_EXCEPTION

%changelog
%autochangelog
