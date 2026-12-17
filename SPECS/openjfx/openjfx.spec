# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global build_number 1

Name:           openjfx
Version:        21.0.13.1
Release:        %autorelease
Summary:        OpenJFX Java platform modules
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://openjfx.io/
VCS:            git:https://github.com/openjdk/jfx21u.git
#!RemoteAsset:  sha256:c54757850cde4b8fde2df8fa9eb4d96e084a45237590266bce2fd4016de363b7
Source0:        https://codeload.github.com/openjdk/jfx21u/tar.gz/refs/tags/%{version}+%{build_number}#/jfx21u-%{version}+%{build_number}.tar.gz
#!RemoteAsset:  sha256:a9194cef1f6a48b2683f3023e947a78cb4e4da48631998b1a0ef5599ca30e2ea
Source1:        https://maven.aliyun.com/repository/central/org/openjfx/javafx/%{version}/javafx-%{version}.pom
#!RemoteAsset:  sha256:802fdd3d93ff428ae5166786e40695b7f49b85b2ed61b5be22414751b521b483
Source2:        https://maven.aliyun.com/repository/central/org/openjfx/javafx-base/%{version}/javafx-base-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)

%description
OpenJFX provides Java libraries for building client applications.

%package base
Summary:        JavaFX properties, bindings, collections and events

%description base
The javafx.base module supplies observable collections, properties, data
binding, events and utility types without the native graphics toolkit.

%prep
%autosetup -n jfx21u-%{version}-%{build_number}
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} modules/javafx.base/pom.xml
%pom_xpath_inject pom:project '<modules><module>modules/javafx.base</module></modules>'
%mvn_package org.openjfx: base
pushd modules/javafx.base
%pom_xpath_inject pom:parent '<relativePath>../../pom.xml</relativePath>'
# The OpenJFX Maven wrapper delegates to a platform-specific artifact.
# Build the pure Java classes directly in the unclassified artifact.
%pom_remove_dep org.openjfx:javafx-base
%pom_add_dep junit:junit::test
%pom_add_dep org.junit.jupiter:junit-jupiter-api::test
%pom_add_dep org.junit.jupiter:junit-jupiter-engine::test
%pom_add_dep org.junit.jupiter:junit-jupiter-params::test
%pom_add_dep org.junit.vintage:junit-vintage-engine::test
# Only JMemoryBuddy in the tests needs the JMX and HotSpot management APIs.
cp -a src/shims/java/. src/test/java/
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:any . '
  <executions><execution>
    <id>default-testCompile</id>
    <configuration><compilerArgs>
      <arg>--add-modules</arg><arg>jdk.management</arg>
      <arg>--add-reads</arg><arg>javafx.base=java.management</arg>
      <arg>--add-reads</arg><arg>javafx.base=jdk.management</arg>
    </compilerArgs></configuration>
  </execution></executions>'
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin:any . '
  <configuration>
    <argLine>--add-modules jdk.management --add-reads javafx.base=java.management --add-reads javafx.base=jdk.management</argLine>
  </configuration>'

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
