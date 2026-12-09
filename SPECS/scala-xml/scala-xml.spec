# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global scala212_version 2.12.20
%global scala213_version 2.13.17
%global java_home        %{_prefix}/lib64/jvm/java-17-openjdk

Name:           scala-xml
Version:        2.3.0
Release:        %autorelease
Summary:        XML processing library for Scala 2.13
License:        Apache-2.0
URL:            https://github.com/scala/scala-xml
#!RemoteAsset:  sha256:5c85afdbda62235c15e491979a061ed0655ca306a9f891a4ec8a1cfec0cec71c
Source0:        https://github.com/scala/scala-xml/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  scala212-bootstrap
BuildRequires:  scala213-bootstrap
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala212_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala213_version})

Requires:       mvn(org.scala-lang:scala-library:%{scala213_version})

%description
The Scala XML library provides XML literals, an in-memory document tree,
parsing, and serialization. This package supports the Scala 2.13 ABI.

%package        -n scala212-xml
Summary:        XML processing library for Scala 2.12
Requires:       mvn(org.scala-lang:scala-library:%{scala212_version})

%description    -n scala212-xml
The Scala XML library for applications built with the Scala 2.12 ABI.

%prep
%autosetup

%build
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"

# Scala 2.12 needs this library while building its compiler.
build_scala_xml() {
    local slot="$1" binary_version="$2" library_version="$3" version_sources="$4"
    local build_dir="target/$binary_version"
    local scala_library
    scala_library=$(xmvn-resolve "org.scala-lang:scala-library:$library_version")

    install -d "$build_dir/classes"
    find shared/src/main/{scala,scala-2,"$version_sources"} -type f -name '*.scala' -print | \
        LC_ALL=C sort > "$build_dir/sources"
    java -Xmx2g -cp "%{_libexecdir}/scala$slot-bootstrap/*" scala.tools.nsc.Main -release:8 \
        -classpath "$scala_library" -d "$build_dir/classes" @"$build_dir/sources"
    cat > "$build_dir/manifest.mf" <<'MANIFEST'
Automatic-Module-Name: scala.xml
Implementation-Version: %{version}
MANIFEST
    install -pm 0644 LICENSE NOTICE "$build_dir/classes/"
    jar --create --file "$build_dir/scala-xml.jar" --manifest "$build_dir/manifest.mf" -C "$build_dir/classes" .

    # Upstream defines the cross-built Maven artifact names in build.sbt.
    cat > "$build_dir/pom.xml" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.scala-lang.modules</groupId>
  <artifactId>scala-xml_$binary_version</artifactId>
  <version>%{version}</version>
  <dependencies>
    <dependency>
      <groupId>org.scala-lang</groupId>
      <artifactId>scala-library</artifactId>
      <version>$library_version</version>
    </dependency>
  </dependencies>
</project>
POM
    %mvn_artifact "$build_dir/pom.xml" "$build_dir/scala-xml.jar"
}

build_scala_xml 212 2.12 %{scala212_version} scala-2.12
build_scala_xml 213 2.13 %{scala213_version} scala-2.13+
%mvn_package :scala-xml_2.12 scala212-xml

%install
%mvn_install

%check
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
cat > target/XmlSmoke.scala <<'SCALA'
object XmlSmoke {
  def main(args: Array[String]): Unit = {
    val xml = scala.xml.XML.loadString("<root><value>openRuyi</value></root>")
    assert((xml \ "value").text == "openRuyi")
  }
}
SCALA

check_scala_xml() {
    local slot="$1" binary_version="$2" library_version="$3"
    local build_dir="target/$binary_version"
    local classpath
    classpath="$build_dir/scala-xml.jar:$(xmvn-resolve "org.scala-lang:scala-library:$library_version")"
    install -d "$build_dir/smoke"
    java -cp "%{_libexecdir}/scala$slot-bootstrap/*" scala.tools.nsc.Main -release:8 \
        -classpath "$classpath" -d "$build_dir/smoke" target/XmlSmoke.scala
    java -cp "$classpath:$build_dir/smoke" XmlSmoke
}
check_scala_xml 212 2.12 %{scala212_version}
check_scala_xml 213 2.13 %{scala213_version}

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files -n scala212-xml -f .mfiles-scala212-xml
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
