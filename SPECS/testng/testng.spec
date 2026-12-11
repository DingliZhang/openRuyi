# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           testng
Version:        7.12.0
Release:        %autorelease
Summary:        Testing framework for Java
License:        Apache-2.0 AND MIT
URL:            https://github.com/testng-team/testng
VCS:            git:https://github.com/testng-team/testng.git
#!RemoteAsset:  sha256:0983e3e7593b87ccb65ef9470034b310d05fbc638386e7b82b0d97676c19e008
Source0:        https://codeload.github.com/testng-team/testng/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:5a055a0cc43ea2af725eb097eeb61e8b462bba075c709d629aa4346659259f02
Source1:        https://maven.aliyun.com/repository/central/org/testng/testng/%{version}/testng-%{version}.pom
Source2:        testng.mf
Source3:        testng.sh
# The upstream report bundles this script and the source archive supplies its licenses.
#!RemoteAsset:  sha256:81aba42cff61ab4f21ddf493eb1873dd9702a685eca9a8a182c9d4002846f0f8
Source4:        https://registry.npmjs.org/jquery/-/jquery-3.6.0.tgz

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -fj -- -Dmaven.compiler.release=11 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  javapackages-tools
BuildRequires:  maven-local
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.webjars:jquery) >= 3.7.1
BuildRequires:  mvn(org.yaml:snakeyaml) >= 2.5

Requires:       java-headless
Requires:       javapackages-tools
Requires:       mvn(com.google.inject:guice)
Requires:       mvn(org.yaml:snakeyaml) >= 2.5
Provides:       bundled(jquery) = 3.6.0

%description
TestNG provides annotations, a test runner, data-driven and parallel tests,
and reports for Java applications. It accepts XML and YAML suite files.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} .
tar -xf %{SOURCE4} package/LICENSE.txt package/external/sizzle/LICENSE.txt package/dist/jquery.min.js
cp -p package/LICENSE.txt LICENSE-jquery.txt
cp -p package/external/sizzle/LICENSE.txt LICENSE-Sizzle.txt
cmp package/dist/jquery.min.js testng-core/src/main/resources/org/testng/jquery-3.6.0.min.js
cp -p LICENSE.txt testng-core/src/main/resources/META-INF/

# Use the installed JCommander and classic SLF4J Logger APIs.
%pom_change_dep org.jcommander:jcommander com.beust:jcommander:1.82
%pom_change_dep org.slf4j:slf4j-api org.slf4j:slf4j-api:1.7.36
%pom_change_dep org.yaml:snakeyaml org.yaml:snakeyaml:2.5
%pom_xpath_remove "pom:dependency[pom:artifactId='snakeyaml']/pom:scope"
%pom_add_dep com.google.code.findbugs:jsr305:3.0.2:provided

# Match Gradle's merged release JAR and retain its service and report resources.
%pom_xpath_inject pom:project '<build><resources>
    <resource><directory>testng-core/src/main/resources</directory></resource>
</resources></build>'
sources_conf='<configuration><compileSourceRoots>
    <compileSourceRoot>testng-asserts/src/main/java</compileSourceRoot>
    <compileSourceRoot>testng-collections/src/main/java</compileSourceRoot>
    <compileSourceRoot>testng-core/src/main/java</compileSourceRoot>
    <compileSourceRoot>testng-core-api/src/main/java</compileSourceRoot>
    <compileSourceRoot>testng-reflection-utils/src/main/java</compileSourceRoot>
    <compileSourceRoot>testng-runner-api/src/main/java</compileSourceRoot>
</compileSourceRoots></configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . "$sources_conf"
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>testng.mf</manifestFile></archive></configuration>'
%mvn_file : %{name}

%install -a
install -Dpm 0755 %{SOURCE3} %{buildroot}%{_bindir}/testng

%check
# Compile the upstream examples and exercise them with the new JAR.
jarfile="$PWD/target/testng-%{version}.jar"
jar --describe-module --file "$jarfile" | grep -F 'org.testng@%{version} automatic'
jar tf "$jarfile" | grep -Fx 'META-INF/services/org.testng.xml.ISuiteParser'
jar tf "$jarfile" | grep -Fx 'testng-1.1.dtd'
dependency_cp=$(build-classpath beust-jcommander/jcommander slf4j/slf4j-api slf4j/slf4j-simple \
    snakeyaml/snakeyaml google-guice/guice guava/guava guava/failureaccess \
    jakarta-inject1.0/javax.inject aopalliance/aopalliance)
test_cp="$jarfile:$dependency_cp:$PWD/target/check/classes"
mkdir -p target/check
test_sources=testng-core/src/test/java/test
javac --release 11 -cp "$test_cp" -d target/check/classes \
    "$test_sources"/simple/SimpleSample.java \
    "$test_sources"/listeners/github1284/{Sample1284,Listener1284}.java \
    "$test_sources"/guice/{GuiceInheritanceTest,GuiceBase,GuiceExampleModule,ISingleton,ExampleSingleton}.java
printf '%s\n' 'name: YAML suite' 'tests:' '  - name: Source sample' \
    '    classes:' '      - test.simple.SimpleSample' > target/check/suite.yaml
java -cp "$test_cp" org.testng.TestNG -d target/check/yaml target/check/suite.yaml
java -cp "$test_cp" org.testng.TestNG -d target/check/listener \
    testng-core/src/test/resources/test/listeners/github1284/github1284_withlistener.xml
java -cp "$test_cp" org.testng.TestNG -d target/check/guice -testclass test.guice.GuiceInheritanceTest
test -s target/check/listener/index.html
cmp package/dist/jquery.min.js target/check/listener/jquery-3.6.0.min.js
grep -F 'testWithListener' target/check/listener/testng-results.xml

%files -f .mfiles
%doc README.md CHANGES.txt
%license LICENSE.txt LICENSE-jquery.txt LICENSE-Sizzle.txt
%{_bindir}/testng

%changelog
%autochangelog
