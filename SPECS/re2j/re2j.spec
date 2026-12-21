# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond gwt_tests 0
%bcond benchmarks 0

Name:           re2j
Version:        1.9
Release:        %autorelease
Summary:        RE2 regular expression library for Java
License:        BSD-3-Clause
URL:            https://github.com/google/re2j
VCS:            git:https://github.com/google/re2j.git
#!RemoteAsset:  sha256:2f4d5ffc5fab52c646f0cf2b290a4476a090eeea53ebb63d25f356cf6c22f25b
Source0:        https://codeload.github.com/google/re2j/tar.gz/refs/tags/re2j-%{version}#/re2j-%{version}.tar.gz
#!RemoteAsset:  sha256:68e709625f80dd2a647533a1a2c6ab8e752b122e86ee7dc4e86a5777d30a594a
Source1:        https://maven.aliyun.com/repository/central/com/google/re2j/re2j/%{version}/re2j-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
%if %{with gwt_tests}
BuildRequires:  mvn(com.google.gwt:gwt-dev)
BuildRequires:  mvn(com.google.gwt:gwt-user)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.truth:truth)
%endif
%if %{with benchmarks}
BuildRequires:  mvn(com.google.caliper:caliper)
%endif

%description
RE2/J is a Java port of the RE2 regular expression engine. It provides
pattern matching and substitution with run time linear in the input size.

%prep
%autosetup -n re2j-re2j-%{version}
cp -p %{SOURCE1} pom.xml
%pom_change_dep org.jspecify:jspecify org.jspecify:jspecify:any:compile
%pom_xpath_inject pom:project '
<build>
  <sourceDirectory>java</sourceDirectory>
  <testSourceDirectory>javatests</testSourceDirectory>
  <testResources>
    <testResource><directory>testdata</directory></testResource>
  </testResources>
</build>'
%pom_add_plugin :maven-compiler-plugin . '<configuration>
    <excludes><exclude>com/google/re2j/super/**</exclude></excludes>
    <testExcludes/>
  </configuration>'
test_excludes="pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:testExcludes"
%pom_add_plugin :maven-surefire-plugin . '
<configuration>
  <useManifestOnlyJar>false</useManifestOnlyJar>
  <includes>
    <include>**/*Test.java</include>
    <include>**/RE2TestNumSubexps.java</include>
  </includes>
</configuration>'

# The upstream GWT integration test needs the separate GWT compiler.
%if %{with gwt_tests}
%pom_add_dep com.google.gwt:gwt-dev:2.8.2:test
%pom_add_dep com.google.gwt:gwt-user:2.8.2:test
%pom_add_dep com.google.guava:guava:18.0:test
%pom_add_dep com.google.truth:truth:0.36:test
sed -i 's@/build/resources/test/@/target/test-classes/@' javatests/com/google/re2j/GWTTest.java
%else
%pom_xpath_inject "$test_excludes" '<testExclude>**/GWTTest.java</testExclude>'
%endif

# Caliper is used only by the separately invoked upstream benchmarks.
%if %{with benchmarks}
%pom_add_dep com.google.caliper:caliper:1.0-beta-2:test
%else
%pom_xpath_inject "$test_excludes" '<testExclude>**/Benchmarks.java</testExclude>'
%endif

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
