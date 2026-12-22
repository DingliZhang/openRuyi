# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

%global xml_version 2.5.0
%global maven_repo https://maven.aliyun.com/repository/central/org/scala-lang

Name:           scala
Version:        2.13.18
Release:        %autorelease
Summary:        Scala compiler and interactive shell
License:        Apache-2.0
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:7eb4e84b20967e49540c288214816f826314bae6c44ec81800b0426a885cd438
Source0:        https://codeload.github.com/scala/scala/tar.gz/refs/tags/v%{version}#/scala-v%{version}.tar.gz
#!RemoteAsset:  sha256:9d7f38f03592b42cec5cafa037808b67114a16ebc92ecebff1f34fe3f6eaae13
Source1:        https://codeload.github.com/scala/scala-xml/tar.gz/refs/tags/v%{xml_version}#/scala-xml-v%{xml_version}.tar.gz
Source2:        build-scala.sh
%if %{with bootstrap}
# Use only the release compiler, library and reflect JARs as build tools.
#!RemoteAsset:  sha256:1834d09fd5c78ec77e9a933ab76c724280a8ec9595a332a6112823787a9ac3e6
Source3:        https://github.com/scala/scala/releases/download/v%{version}/scala-%{version}.tgz
%endif
# Use the Maven metadata published by the upstream sbt build.
#!RemoteAsset:  sha256:c3fb118214e12399857f4aeaa3033ab8b06f6edbeec9bfe4cb5f0101c034c21d
Source10:       %{maven_repo}/scala-library/%{version}/scala-library-%{version}.pom
#!RemoteAsset:  sha256:039a53586af54d820caaaf916fa6223c1ae5b6ae04202c8a3bc982f8efaba75f
Source11:       %{maven_repo}/scala-reflect/%{version}/scala-reflect-%{version}.pom
#!RemoteAsset:  sha256:eb02cef7faa0c4dee7be6a983e8ee93f7fe16ffc3e7c0163c597f1f5c441486a
Source12:       %{maven_repo}/scala-compiler/%{version}/scala-compiler-%{version}.pom
#!RemoteAsset:  sha256:45aeace646b2845282b5ef3b5cae3c7240937301f0f17bf99af68f57649c2352
Source13:       %{maven_repo}/scalap/%{version}/scalap-%{version}.pom
#!RemoteAsset:  sha256:0fd73e40f18ffe4195c23e6f847fd8fba71ce3bfcce23c4a47ae9f1a4a754391
Source14:       %{maven_repo}/modules/scala-xml_2.13/%{xml_version}/scala-xml_2.13-%{xml_version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
%if %{without bootstrap}
BuildRequires:  %{name}
BuildRequires:  %{name}-library
BuildRequires:  %{name}-reflect
%endif
BuildRequires:  mvn(io.github.java-diff-utils:java-diff-utils)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jline:jline-builtins)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jline:jline-terminal-jni)
BuildRequires:  mvn(org.scala-lang.modules:scala-asm)
BuildRequires:  mvn(xerces:xercesImpl)

%description
Scala is a statically typed language for the JVM. This package includes
the compiler, interpreter, Scaladoc and the Scala class file decoder.

%global scala_version %{version}

%package library
Summary:        Scala 2.13 standard library

%description library
The Scala 2.13 standard library provides
the collections, types and runtime support for Scala programs.

%package reflect
Summary:        Scala 2.13 reflection library

%description reflect
The Scala 2.13 reflection library provides
runtime reflection and access to Scala types and symbols.

%package xml
Version:        %{xml_version}
Summary:        Scala 2.13 XML library

%description xml
The Scala 2.13 XML library provides
XML literals, parsers, serializers and an XML document model.

%prep
%setup -q -c -n scala-%{scala_version} -a 1
# The sbt test fixtures include prebuilt JARs.
find scala-* -name '*.jar' -delete
mkdir target
%if %{with bootstrap}
mkdir bootstrap
tar -xzf %{SOURCE3} -C bootstrap --strip-components=2 \
    scala-%{scala_version}/lib/scala-{compiler,library,reflect}.jar
%endif
cp -p %{SOURCE10} target/scala-library.pom
cp -p %{SOURCE11} target/scala-reflect.pom
cp -p %{SOURCE12} target/scala-compiler.pom
cp -p %{SOURCE13} target/scalap.pom
cp -p %{SOURCE14} target/scala-xml.pom

%pom_add_dep org.scala-lang.modules:scala-asm target/scala-compiler.pom
%pom_xpath_remove 'pom:dependency[pom:artifactId="jline"]/pom:classifier' target/scala-compiler.pom
%pom_change_dep org.jline:jline org.jline:jline-reader target/scala-compiler.pom
%pom_add_dep org.jline:jline-terminal target/scala-compiler.pom
%pom_add_dep org.jline:jline-builtins target/scala-compiler.pom
%pom_add_dep org.jline:jline-terminal-jni::runtime target/scala-compiler.pom

%mvn_package :scala-library library
%mvn_package :scala-reflect reflect
%mvn_package :scala-xml_2.13 xml

%build
%if %{with bootstrap}
compiler=$PWD/bootstrap
%else
compiler=%{_libexecdir}/scala/2.13/lib
%endif
bash %{SOURCE2} %{scala_version} %{xml_version} "$compiler"
for module in scala-library scala-reflect scala-compiler scalap scala-xml; do
    %mvn_artifact "target/$module.pom" "target/$module.jar"
done

%install -a
home=%{_libexecdir}/scala/2.13
jarbase=$(realpath -ms --relative-to="$home/lib" %{_javadir})
mkdir -p %{buildroot}%{_bindir} "%{buildroot}$home"/{bin,lib}
for tool in scala scalac scaladoc scalap fsc; do
    install -pm 0755 "target/bin/$tool" "%{buildroot}$home/bin/"
    ln -s "$(realpath -ms --relative-to=%{_bindir} "$home/bin/$tool")" "%{buildroot}%{_bindir}/$tool"
done
for module in scala-compiler scala-library scala-reflect scalap; do
    ln -s "$jarbase/%{name}/$module.jar" "%{buildroot}$home/lib/$module.jar"
done
tr ':' '\n' < target/deps | while read -r jar; do
    ln -s "$(realpath -ms --relative-to="$home/lib" "$jar")" "%{buildroot}$home/lib/"
done

%check
top=$PWD
cd scala-xml-%{xml_version}
out="$top/target"
compilerCp="$out/*:$(cat "$top/target/deps")"
testcp=$(xmvn-resolve -c junit:junit org.hamcrest:hamcrest xerces:xercesImpl org.apache.commons:commons-lang3)
mkdir -p "$out/test-classes"
cp -a jvm/src/test/resources/. "$out/test-classes/"
find {shared,jvm}/src/test/{scala,scala-2.x} -name '*.scala' -print | LC_ALL=C sort > "$out/xml-test.sources"
java -Xmx2g -XX:ActiveProcessorCount=4 -cp "$compilerCp" scala.tools.nsc.Main -Xxml:coalescing -release:8 -encoding UTF-8 \
    -classpath "$compilerCp:$testcp" -d "$out/test-classes" @"$out/xml-test.sources"
classes=$(cd "$out/test-classes" && find . \( -name '*Test.class' -o -name '*TestJVM.class' -o -name "*Test*2x.class" -o -name CompilerErrors.class \) \
    -not -name '*$*' | sed -e 's|^./||' -e 's|/|.|g' -e 's|\.class$||' | LC_ALL=C sort)
java -Xmx2g -XX:ActiveProcessorCount=4 -cp "$out/test-classes:$compilerCp:$testcp" org.junit.runner.JUnitCore $classes

%files -f .mfiles
%doc scala-%{scala_version}/README.md
%license scala-%{scala_version}/LICENSE scala-%{scala_version}/NOTICE
%dir %{_libexecdir}/scala
%{_libexecdir}/scala/2.13
%{_bindir}/scala
%{_bindir}/scalac
%{_bindir}/scaladoc
%{_bindir}/scalap
%{_bindir}/fsc

%files library -f .mfiles-library
%license scala-%{scala_version}/LICENSE scala-%{scala_version}/NOTICE

%files reflect -f .mfiles-reflect
%license scala-%{scala_version}/LICENSE scala-%{scala_version}/NOTICE

%files xml -f .mfiles-xml
%license scala-xml-%{xml_version}/LICENSE scala-xml-%{xml_version}/NOTICE

%changelog
%autochangelog
