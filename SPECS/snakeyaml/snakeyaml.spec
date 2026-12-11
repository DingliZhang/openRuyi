# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           snakeyaml
Version:        2.5
Release:        %autorelease
Summary:        YAML parser and emitter for Java
License:        Apache-2.0
URL:            https://bitbucket.org/snakeyaml/snakeyaml
VCS:            git:https://bitbucket.org/snakeyaml/snakeyaml.git
#!RemoteAsset:  sha256:87a0841bef91dc8c29204dbd9072a3314f6af6f337d270e8c3f90cb0f2094cc2
Source0:        https://bitbucket.org/snakeyaml/snakeyaml/get/snakeyaml-%{version}.tar.gz
Source1:        snakeyaml.mf

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  maven-surefire-provider-junit5
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
SnakeYAML parses and emits YAML 1.1 and maps YAML data to Java objects.

%prep
%autosetup -n snakeyaml-snakeyaml-225cf7b0166c
cp -p %{SOURCE1} .

# Keep the Java 8 classes, Java 9 module descriptor and OSGi bundle headers.
%pom_xpath_set pom:project/pom:packaging jar
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[not(pom:artifactId='maven-compiler-plugin' or pom:artifactId='maven-surefire-plugin')]"
%pom_xpath_remove "pom:execution[pom:id='module-info-compile']/pom:configuration/pom:jdkToolchain"
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>snakeyaml.mf</manifestFile></archive></configuration>'

# Preserve the binary fuzzer inputs and filter only the classpath fixture.
%pom_xpath_remove pom:build/pom:testResources
%pom_xpath_inject pom:build '<testResources>
    <testResource><directory>src/test/resources</directory>
        <excludes><exclude>org/yaml/snakeyaml/issues/issue318/classpath.properties</exclude></excludes>
    </testResource>
    <testResource><directory>src/test/resources</directory><filtering>true</filtering>
        <includes><include>org/yaml/snakeyaml/issues/issue318/classpath.properties</include></includes>
    </testResource>
</testResources>'

# Skip integration fixtures whose optional test libraries are outside the bootstrap.
%pom_remove_dep org.apache.velocity:velocity-engine-core
%pom_remove_dep joda-time:joda-time
%pom_remove_dep org.projectlombok:lombok
%pom_remove_dep com.fasterxml.jackson.dataformat:jackson-dataformat-yaml
%pom_remove_dep org.openjdk.jmh:jmh-core
%pom_remove_dep org.openjdk.jmh:jmh-generator-annprocess
test_excludes='<testExcludes>
    <testExclude>**/jodatime/**</testExclude>
    <testExclude>**/VelocityTest.java</testExclude>
    <testExclude>**/ApplicationProperties.java</testExclude>
    <testExclude>**/EnvLombokTest.java</testExclude>
    <testExclude>**/YamlExecuteProcessContextTest.java</testExclude>
    <testExclude>**/JacksonTest.java</testExclude>
    <testExclude>**/jmh/**</testExclude>
</testExcludes>'
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" "$test_excludes"

%check
jar --describe-module --file target/%{name}-%{version}.jar --release 9 | grep -F 'org.yaml.snakeyaml'
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
