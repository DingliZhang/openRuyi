# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           spark-python-java-libs
Version:        1.0
Release:        %autorelease
Summary:        Py4J and Pickle Java libraries used by Spark
License:        BSD-3-Clause AND MIT
URL:            https://www.py4j.org/
#!RemoteAsset:  sha256:651c899e7da5a48162820591470f86ceec91150b314ce740735717055cdf62f6
Source0:        %{maven_central_mirror}/net/sf/py4j/py4j/0.10.9.9/py4j-0.10.9.9-sources.jar
#!RemoteAsset:  sha256:e347eb0fb92254c76277b296ec72d1e07a5c1af11b037237e59683d3cf565b37
Source1:        %{maven_central_mirror}/net/razorvine/pickle/1.5/pickle-1.5-sources.jar
Source2:        LICENSE-py4j
Source3:        LICENSE-pickle
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Py4J and the Razorvine Pickle Java library used by Spark Python support.
%prep
%autosetup -c -T
install -d py4j pickle
(cd py4j && unzip -q %{SOURCE0})
(cd pickle && unzip -q %{SOURCE1})
cp -p %{SOURCE2} LICENSE-py4j.txt
cp -p %{SOURCE3} LICENSE-pickle.txt
cat > py4j.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>net.sf.py4j</groupId><artifactId>py4j</artifactId><version>0.10.9.9</version><packaging>jar</packaging></project>
POM
cat > pickle.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>net.razorvine</groupId><artifactId>pickle</artifactId><version>1.5</version><packaging>jar</packaging></project>
POM
%build
compile_one() {
    module="$1"
    install -d "target/$module-classes"
    find "$module" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "target/$module-sources"
    javac --release 11 -encoding UTF-8 -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/$module.jar" -C "target/$module-classes" .
}
compile_one py4j
compile_one pickle
%mvn_artifact py4j.pom target/py4j.jar
%mvn_artifact pickle.pom target/pickle.jar
%install
%mvn_install
%check
jar tf target/py4j.jar | grep -Fx 'py4j/GatewayServer.class'
jar tf target/pickle.jar | grep -Fx 'net/razorvine/pickle/Pickler.class'
%files -f .mfiles
%license LICENSE-py4j.txt LICENSE-pickle.txt
%changelog
%autochangelog
