# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global scala_bootstrap %{_libexecdir}/scala213-bootstrap
%global java_home       %{_prefix}/lib64/jvm/java-25-openjdk

Name:           scala213-library
Version:        2.13.18
Release:        %autorelease
Summary:        Scala 2.13 standard library
License:        Apache-2.0
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:7eb4e84b20967e49540c288214816f826314bae6c44ec81800b0426a885cd438
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{version}.tar.gz#/scala-%{version}.tar.gz
# Use the Aliyun Maven Central mirror for the release POM.
#!RemoteAsset:  sha256:c3fb118214e12399857f4aeaa3033ab8b06f6edbeec9bfe4cb5f0101c034c21d
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/scala-library/%{version}/scala-library-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  scala213-bootstrap

%description
The standard classes, collections, and runtime support for Scala 2.13.
This release can be installed alongside the standard libraries for other
Scala binary versions.

%prep
%autosetup -n scala-%{version}

%build
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
install -d target/classes
find src/library -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > target/sources
java -Xmx3g -cp "%{scala_bootstrap}/*" scala.tools.nsc.Main -release:8 \
    -classpath "%{scala_bootstrap}/scala-library.jar" -d target/classes @target/sources
find src/library -type f -name '*.java' -print | LC_ALL=C sort > target/java-sources
javac --release 8 -cp target/classes -d target/classes @target/java-sources
cat > target/classes/library.properties <<'PROPERTIES'
copyright.string=Copyright 2002-2025, LAMP/EPFL and Lightbend, Inc. dba Akka
version.number=%{version}
maven.version.number=%{version}
osgi.version.number=%{version}
PROPERTIES
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: scala.library
Implementation-Version: %{version}
MANIFEST
install -pm 0644 LICENSE NOTICE target/classes/
jar --create --file target/scala-library.jar --manifest target/manifest.mf -C target/classes .

%mvn_compat_version org.scala-lang:scala-library %{version}
%mvn_artifact %{SOURCE1} target/scala-library.jar

%install
%mvn_install

%check
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
install -d target/smoke
cat > target/Smoke.scala <<'SCALA'
object Smoke {
  def main(args: Array[String]): Unit = {
    require(List(1, 2, 3).sum == 6)
    require(scala.util.Properties.versionNumberString == "%{version}")
  }
}
SCALA
java -cp "%{scala_bootstrap}/*" scala.tools.nsc.Main -classpath target/scala-library.jar \
    -d target/smoke target/Smoke.scala
java -cp target/scala-library.jar:target/smoke Smoke

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
