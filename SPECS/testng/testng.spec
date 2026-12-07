# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Fetch library artifacts through the Maven Central mirror used by OBS.
%global maven_central_mirror https://maven.aliyun.com/repository/central
%global testng_home %{_datadir}/testng

Name:           testng
Version:        7.12.0
Release:        %autorelease
Summary:        Testing framework for Java
License:        Apache-2.0 AND MIT AND LicenseRef-openRuyi-Public-Domain
URL:            https://github.com/testng-team/testng
VCS:            git:https://github.com/testng-team/testng.git
#!RemoteAsset:  sha256:0983e3e7593b87ccb65ef9470034b310d05fbc638386e7b82b0d97676c19e008
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:e65f49c2119a1859b9076061e561fb5958a2fa6ffdb49f051ca8d59a0b3f87e4
Source1:        %{maven_central_mirror}/org/jcommander/jcommander/1.83/jcommander-1.83.jar
#!RemoteAsset:  sha256:a12578dde1ba00bd9b816d388a0b879928d00bab3c83c240f7013bf4196c579a
Source2:        %{maven_central_mirror}/org/slf4j/slf4j-api/2.0.16/slf4j-api-2.0.16.jar
#!RemoteAsset:  sha256:1467931448a0817696ae2805b7b8b20bfb082652bf9c4efaed528930dc49389b
Source3:        %{maven_central_mirror}/org/yaml/snakeyaml/2.2/snakeyaml-2.2.jar
#!RemoteAsset:  sha256:4130e50bfac48099c860f0d903b91860c81a249c90f38245f8fed58fc817bc26
Source4:        %{maven_central_mirror}/com/google/inject/guice/5.1.0/guice-5.1.0.jar
#!RemoteAsset:  sha256:e6dd072f9d3fe02a4600688380bd422bdac184caf6fe2418cfdd0934f09432aa
Source5:        %{maven_central_mirror}/com/google/guava/guava/30.1-jre/guava-30.1-jre.jar
#!RemoteAsset:  sha256:91c77044a50c481636c32d916fd89c9118a72195390452c81065080f957de7ff
Source6:        %{maven_central_mirror}/javax/inject/javax.inject/1/javax.inject-1.jar
#!RemoteAsset:  sha256:0addec670fedcd3f113c5c8091d783280d23f75e3acb841b61a9cdb079376a08
Source7:        %{maven_central_mirror}/aopalliance/aopalliance/1.0/aopalliance-1.0.jar
#!RemoteAsset:  sha256:a171ee4c734dd2da837e4b16be9df4661afab72a41adaf31eb84dfdaf936ca26
Source8:        %{maven_central_mirror}/com/google/guava/failureaccess/1.0.1/failureaccess-1.0.1.jar
# Annotations used when compiling the framework.
#!RemoteAsset:  sha256:766ad2a0783f2687962c8ad74ceecc38a28b9f72a2d085ee438b7813e928d0c7
Source9:        %{maven_central_mirror}/com/google/code/findbugs/jsr305/3.0.2/jsr305-3.0.2.jar
#!RemoteAsset:  sha256:d4db9ebe6f29f5168eac45ad713f055623ac5d0dcd5ba92da23d650ae012020d
Source10:       https://raw.githubusercontent.com/jquery/jquery/3.6.0/LICENSE.txt#/jquery-LICENSE.txt

BuildArch:      noarch
BuildRequires:  java-devel

Provides:       bundled(aopalliance) = 1.0
Provides:       bundled(failureaccess) = 1.0.1
Provides:       bundled(guava) = 30.1
Provides:       bundled(guice) = 5.1.0
Provides:       bundled(javax.inject) = 1
Provides:       bundled(jcommander) = 1.83
Provides:       bundled(jquery) = 3.6.0
Provides:       bundled(slf4j-api) = 2.0.16
Provides:       bundled(snakeyaml) = 2.2

Requires:       java-headless

%description
TestNG provides a test runner, data-driven tests, parallel execution,
and reports for Java applications. It can run test suites from XML
or YAML files or directly from test classes.

%prep
%autosetup
cp -p %{SOURCE10} LICENSE-jquery.txt

%build
mkdir -p build-rpm/classes build-rpm/lib
install -pm 0644 -t build-rpm/lib %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} \
    %{SOURCE6} %{SOURCE7} %{SOURCE8}
find testng-asserts/src/main/java testng-collections/src/main/java testng-core/src/main/java \
    testng-core-api/src/main/java testng-reflection-utils/src/main/java testng-runner-api/src/main/java \
    -name '*.java' | LC_ALL=C sort > build-rpm/main.sources
javac --release 17 -encoding UTF-8 -proc:none -cp "%{SOURCE9}:build-rpm/lib/*" \
    -d build-rpm/classes @build-rpm/main.sources
cp -pr testng-core/src/main/resources/. build-rpm/classes/
cat > build-rpm/manifest.mf <<'EOF'
Automatic-Module-Name: org.testng
Implementation-Version: %{version}
Bundle-ManifestVersion: 2
Bundle-Name: TestNG
Bundle-SymbolicName: org.testng
Bundle-Version: %{version}
Bundle-Vendor: TestNG
Bundle-License: Apache-2.0
DynamicImport-Package: *
Import-Package: com.beust.jcommander;version="1.83",org.slf4j;version="2.0",
 com.google.inject;version="1.4";resolution:=optional,
 org.yaml.snakeyaml;version="2.0";resolution:=optional,
 org.yaml.snakeyaml.nodes;version="2.0";resolution:=optional,
 org.yaml.snakeyaml.constructor;version="2.0";resolution:=optional
Export-Package: org.testng,org.testng.annotations,org.testng.asserts,
 org.testng.collections,org.testng.internal,org.testng.internal.annotations,
 org.testng.internal.collections,org.testng.internal.invokers,
 org.testng.internal.invokers.objects,org.testng.internal.objects,
 org.testng.internal.objects.pojo,org.testng.internal.reflect,
 org.testng.internal.thread,org.testng.internal.thread.graph,org.testng.log,
 org.testng.log4testng,org.testng.reporters,org.testng.reporters.jq,
 org.testng.reporters.util,org.testng.thread,org.testng.util,org.testng.xml,
 org.testng.xml.internal
EOF
jar --create --file build-rpm/testng.jar --manifest build-rpm/manifest.mf \
    --main-class org.testng.TestNG -C build-rpm/classes .

%install
install -Dpm 0644 build-rpm/testng.jar %{buildroot}%{_datadir}/java/testng-%{version}.jar
ln -s testng-%{version}.jar %{buildroot}%{_datadir}/java/testng.jar
install -d %{buildroot}%{testng_home}/lib %{buildroot}%{_bindir}
install -pm 0644 -t %{buildroot}%{testng_home}/lib build-rpm/lib/*.jar
cat > %{buildroot}%{_bindir}/testng <<'EOF'
#!/bin/sh
exec java -cp "%{_datadir}/java/testng.jar:%{testng_home}/lib/*:${CLASSPATH:-.}" org.testng.TestNG "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/testng

%check
mkdir -p build-rpm/tests
test_cp="%{buildroot}%{_datadir}/java/testng.jar:%{buildroot}%{testng_home}/lib/*:build-rpm/tests"
javac --release 17 -encoding UTF-8 -proc:none -cp "$test_cp" -d build-rpm/tests \
    testng-core/src/test/java/test/simple/SimpleSample.java
java -cp "$test_cp" org.testng.TestNG -testclass test.simple.SimpleSample -d build-rpm/reports
cat > build-rpm/suite.yaml <<'EOF'
name: Source sample
tests:
  - name: Simple sample
    classes:
      - test.simple.SimpleSample
EOF
java -cp "$test_cp" org.testng.TestNG -d build-rpm/yaml-reports build-rpm/suite.yaml

%files
%doc README.md CHANGES.txt
%license LICENSE.txt LICENSE-jquery.txt
%{_bindir}/testng
%{_datadir}/java/testng-%{version}.jar
%{_datadir}/java/testng.jar
%{testng_home}/

%changelog
%autochangelog
