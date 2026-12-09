# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
%global scala_version 2.13.18
Name:           scala-parallel-collections
Version:        1.2.0
Release:        %autorelease
Summary:        Parallel collections for Scala 2.13
License:        Apache-2.0
URL:            https://github.com/scala/scala-parallel-collections
VCS:            git:https://github.com/scala/scala-parallel-collections.git
#!RemoteAsset:  sha256:eeb64bdab2832840ea41ea65fd2a4edefa2032706f03cbe7ca18aa3292da6cab
Source0:        %{maven_central_mirror}/org/scala-lang/modules/scala-parallel-collections_2.13/%{version}/scala-parallel-collections_2.13-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.scala-lang:scala-compiler:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{scala_version})
%description
Parallel collection implementations for Scala 2.13, used by Apache Spark.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > scala-parallel-collections_2.13.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.scala-lang.modules</groupId><artifactId>scala-parallel-collections_2.13</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>%{scala_version}</version></dependency></dependencies></project>
POM
%build
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:%{scala_version})
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{scala_version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{scala_version})
install -d target/classes
find scala -type f -name '*.scala' -print | LC_ALL=C sort > sources
java -Xmx2g -cp "$scala_compiler:$scala_library:$scala_reflect" scala.tools.nsc.Main \
    -release:8 -classpath "$scala_library" -d target/classes @sources
jar --create --file target/scala-parallel-collections_2.13.jar -C target/classes .
%mvn_artifact scala-parallel-collections_2.13.pom target/scala-parallel-collections_2.13.jar
%install
%mvn_install
%check
jar tf target/scala-parallel-collections_2.13.jar | grep -Fx 'scala/collection/parallel/ParIterableLike.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
