# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           pickle
Version:        1.5
Release:        %autorelease
Summary:        Python object serialization for Java
License:        MIT
URL:            https://github.com/irmen/pickle
VCS:            git:https://github.com/irmen/pickle.git
#!RemoteAsset:  sha256:e347eb0fb92254c76277b296ec72d1e07a5c1af11b037237e59683d3cf565b37
Source0:        %{maven_central_mirror}/net/razorvine/pickle/%{version}/pickle-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Java implementation of Python pickle serialization used by PySpark.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > pickle.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>net.razorvine</groupId><artifactId>pickle</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find . -type f -name '*.java' -not -path './target/*' | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
jar --create --file target/pickle.jar -C target/classes .
%mvn_artifact pickle.pom target/pickle.jar
%install
%mvn_install
%check
jar tf target/pickle.jar | grep -Fx 'net/razorvine/pickle/Pickler.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
