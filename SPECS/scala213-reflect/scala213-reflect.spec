# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global scala_bootstrap %{_libexecdir}/scala213-bootstrap
%global java_home       %{_prefix}/lib64/jvm/java-25-openjdk

Name:           scala213-reflect
Version:        2.13.18
Release:        %autorelease
Summary:        Scala 2.13 reflection library
License:        Apache-2.0
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:7eb4e84b20967e49540c288214816f826314bae6c44ec81800b0426a885cd438
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{version}.tar.gz#/scala-%{version}.tar.gz
# Use the Aliyun Maven Central mirror for the release POM.
#!RemoteAsset:  sha256:039a53586af54d820caaaf916fa6223c1ae5b6ae04202c8a3bc982f8efaba75f
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/scala-reflect/%{version}/scala-reflect-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  scala213-bootstrap
BuildRequires:  mvn(org.scala-lang:scala-library:%{version})

Requires:       mvn(org.scala-lang:scala-library:%{version})

%description
Compile-time and runtime reflection APIs for Scala 2.13, with support for
type tags, symbol inspection, and Scala macros.

%prep
%autosetup -n scala-%{version}

%build
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{version})
install -d target/classes
find src/reflect -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > target/sources
java -Xmx3g -cp "%{scala_bootstrap}/*" scala.tools.nsc.Main -release:8 \
    -classpath "$scala_library" -d target/classes @target/sources
find src/reflect -type f -name '*.java' -print | LC_ALL=C sort > target/java-sources
javac --release 8 -cp "target/classes:$scala_library" -d target/classes @target/java-sources
cat > target/classes/reflect.properties <<'PROPERTIES'
copyright.string=Copyright 2002-2025, LAMP/EPFL and Lightbend, Inc. dba Akka
version.number=%{version}
maven.version.number=%{version}
osgi.version.number=%{version}
PROPERTIES
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: scala.reflect
Implementation-Version: %{version}
MANIFEST
install -pm 0644 LICENSE NOTICE target/classes/
jar --create --file target/scala-reflect.jar --manifest target/manifest.mf -C target/classes .

%mvn_compat_version org.scala-lang:scala-reflect %{version}
%mvn_artifact %{SOURCE1} target/scala-reflect.jar

%install
%mvn_install

%check
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
install -d target/smoke
cat > target/ReflectSmoke.scala <<'SCALA'
import scala.reflect.runtime.universe._

object ReflectSmoke {
  def main(args: Array[String]): Unit = {
    require(typeOf[List[Int]] <:< typeOf[Seq[Int]])
  }
}
SCALA
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{version})
classpath="target/scala-reflect.jar:$scala_library"
java -cp "%{scala_bootstrap}/*" scala.tools.nsc.Main -release:8 \
    -classpath "$classpath" -d target/smoke target/ReflectSmoke.scala
java -cp "$classpath:target/smoke" ReflectSmoke

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
