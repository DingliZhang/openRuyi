# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jmh_home %{_datadir}/jmh
%global jopt_version 5.0.4
%global math_version 3.6.1

# Use the same Maven Central mirror as the Maven package.
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jmh
Version:        1.37
Release:        %autorelease
Summary:        Java Microbenchmark Harness
License:        (GPL-2.0-only WITH Classpath-exception-2.0) AND Apache-2.0 AND MIT
URL:            https://openjdk.org/projects/code-tools/jmh/
VCS:            git:https://github.com/openjdk/jmh.git
#!RemoteAsset:  sha256:d6bc79d4b49c975573f7771c92e2b8ce93117e695a8b937bc9ab70f5d8c14867
Source0:        https://github.com/openjdk/jmh/archive/refs/tags/%{version}.tar.gz
#!RemoteAsset:  sha256:df26cc58f235f477db07f753ba5a3ab243ebe5789d9f89ecf68dd62ea9a66c28
Source1:        %{maven_central_mirror}/net/sf/jopt-simple/jopt-simple/%{jopt_version}/jopt-simple-%{jopt_version}.jar
#!RemoteAsset:  sha256:1e56d7b058d28b65abd256b8458e3885b674c1d588fa43cd7d1cbb9c7ef2b308
Source2:        %{maven_central_mirror}/org/apache/commons/commons-math3/%{math_version}/commons-math3-%{math_version}.jar
#!RemoteAsset:  sha256:8e495b634469d64fb8acfa3495a065cbacc8a0fff55ce1e31007be4c16dc57d3
Source3:        %{maven_central_mirror}/junit/junit/4.13.2/junit-4.13.2.jar
#!RemoteAsset:  sha256:66fdef91e9739348df7a096aa384a5685f4e875584cce89386a7a47251c4d8e9
Source4:        %{maven_central_mirror}/org/hamcrest/hamcrest-core/1.3/hamcrest-core-1.3.jar
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  unzip

Provides:       bundled(commons-math3) = %{math_version}
Provides:       bundled(jopt-simple) = %{jopt_version}

Requires:       java-headless

%description
JMH builds and runs microbenchmarks for the JVM. This package includes
the harness, the annotation processor, and the libraries used by the
OpenJDK microbenchmark suite. Point --with-jmh at %{jmh_home} when
configuring OpenJDK.

%prep
%autosetup
mkdir -p notices
unzip -j %{SOURCE2} META-INF/LICENSE.txt META-INF/NOTICE.txt -d notices

%build
# Compile the two JMH modules used by the OpenJDK microbenchmark suite.
mkdir -p build-rpm/core build-rpm/annprocess
find jmh-core/src/main/java -name '*.java' | LC_ALL=C sort > build-rpm/core.sources
find jmh-generator-annprocess/src/main/java -name '*.java' | LC_ALL=C sort > build-rpm/annprocess.sources
javac -source 8 -target 8 -encoding UTF-8 -proc:none -cp '%{SOURCE1}:%{SOURCE2}' \
    -d build-rpm/core @build-rpm/core.sources
javac -source 8 -target 8 -encoding UTF-8 -proc:none -cp build-rpm/core \
    -d build-rpm/annprocess @build-rpm/annprocess.sources
cp -pr jmh-core/src/main/resources/. build-rpm/core/
cp -pr jmh-generator-annprocess/src/main/resources/. build-rpm/annprocess/
build_date=$(date -u -d "@${SOURCE_DATE_EPOCH:-$(stat -c %%Y pom.xml)}" +%%Y/%%m/%%d)
sed -i -e 's|${project.version}|%{version}|' -e 's|${buildDate}|'"$build_date"'|' build-rpm/core/jmh.properties
jar cf build-rpm/jmh-core-%{version}.jar -C build-rpm/core .
jar cf build-rpm/jmh-generator-annprocess-%{version}.jar -C build-rpm/annprocess .

%install
install -d %{buildroot}%{jmh_home} %{buildroot}%{_bindir}
install -pm0644 -t %{buildroot}%{jmh_home} build-rpm/*.jar %{SOURCE1} %{SOURCE2}
cat > %{buildroot}%{_bindir}/jmh <<'EOF'
#!/bin/sh
exec "${JAVA_HOME:+$JAVA_HOME/bin/}java" -cp '%{jmh_home}/*':"${CLASSPATH:-.}" org.openjdk.jmh.Main "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/jmh

%check
test_cp="%{buildroot}%{jmh_home}/*:%{SOURCE3}:%{SOURCE4}:build-rpm/test"
mkdir -p build-rpm/test build-rpm/benchmark
find jmh-core/src/test/java -name '*.java' | LC_ALL=C sort > build-rpm/test.sources
javac -encoding UTF-8 -proc:none -cp "$test_cp" -d build-rpm/test @build-rpm/test.sources
cp -pr jmh-core/src/test/resources/. build-rpm/test/
test_classes=$(sed -n '/Test[^/]*\.java$/p' build-rpm/test.sources | \
    sed -e 's|^jmh-core/src/test/java/||' -e 's|/|.|g' -e 's|\.java$||')
java -cp "$test_cp" org.junit.runner.JUnitCore $test_classes

benchmark_cp="%{buildroot}%{jmh_home}/*:build-rpm/benchmark"
javac -cp "$benchmark_cp" -processor org.openjdk.jmh.generators.BenchmarkProcessor \
    -d build-rpm/benchmark jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_01_HelloWorld.java
java -cp "$benchmark_cp" org.openjdk.jmh.Main '^org\.openjdk\.jmh\.samples\.JMHSample_01_HelloWorld\.' \
    -f 1 -wi 0 -i 1 -r 100ms -t 1 -foe true

%files
%license LICENSE THIRD-PARTY notices
%doc README.md
%{_bindir}/jmh
%{jmh_home}/

%changelog
%autochangelog
