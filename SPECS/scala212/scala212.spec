# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

%global xml_version 2.5.0
%global maven_repo https://maven.aliyun.com/repository/central/org/scala-lang

Name:           scala212
Version:        2.12.21
Release:        %autorelease
Summary:        Scala 2.12 compiler and interactive shell
License:        Apache-2.0
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:2f77be2791275ba2b5d5309e8222e38d613b72bbd317981ca64f64c991257a1d
Source0:        https://codeload.github.com/scala/scala/tar.gz/refs/tags/v%{version}#/scala-v%{version}.tar.gz
#!RemoteAsset:  sha256:9d7f38f03592b42cec5cafa037808b67114a16ebc92ecebff1f34fe3f6eaae13
Source1:        https://codeload.github.com/scala/scala-xml/tar.gz/refs/tags/v%{xml_version}#/scala-xml-v%{xml_version}.tar.gz
Source2:        build-scala.sh
%if %{with bootstrap}
# Use only the release compiler, library and reflect JARs as build tools.
#!RemoteAsset:  sha256:13bad6399f433ae244e98834aa79f393cb43b46b94ec34662d50d678cb4009ea
Source3:        https://github.com/scala/scala/releases/download/v%{version}/scala-%{version}.tgz
%endif
# Use the Maven metadata published by the upstream sbt build.
#!RemoteAsset:  sha256:f0cb22adb1668ede4b19e273096e9d97cd35f9864c7f28b5a2e5c21e08ca6847
Source10:       %{maven_repo}/scala-library/%{version}/scala-library-%{version}.pom
#!RemoteAsset:  sha256:66dc35aa4123efd8a550b963d82fdfa2bad17878d627647e39967acb4b7b4167
Source11:       %{maven_repo}/scala-reflect/%{version}/scala-reflect-%{version}.pom
#!RemoteAsset:  sha256:4253340c4791b50e487ebebc35832e412279a6a6743d92948904166147fbeaea
Source12:       %{maven_repo}/scala-compiler/%{version}/scala-compiler-%{version}.pom
#!RemoteAsset:  sha256:99010e7011c711777202147380baa0763675269ae0c2670b697df0c662bba3c9
Source13:       %{maven_repo}/scalap/%{version}/scalap-%{version}.pom
#!RemoteAsset:  sha256:075a532752a3d9ac84f9f59bf42901e927d3db755fbaad8a0463ffafd0d4d8c7
Source14:       %{maven_repo}/modules/scala-xml_2.12/%{xml_version}/scala-xml_2.12-%{xml_version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
%if %{without bootstrap}
BuildRequires:  %{name}
BuildRequires:  %{name}-library
BuildRequires:  %{name}-reflect
%endif
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.scala-lang.modules:scala-asm)
BuildRequires:  mvn(xerces:xercesImpl)
Obsoletes:      scala-compat <= %{version}

%description
Compiler, interpreter, Scaladoc and class file decoder for projects
targeting the Scala 2.12 binary interface. The commands carry a -2.12 suffix.

%global scala_version %{version}

%package library
Summary:        Scala 2.12 standard library
Obsoletes:      scala-compat-library <= %{scala_version}

%description library
The Scala 2.12 standard library provides
the collections, types and runtime support for Scala programs.

%package reflect
Summary:        Scala 2.12 reflection library
Obsoletes:      scala-compat-reflect <= %{scala_version}

%description reflect
The Scala 2.12 reflection library provides
runtime reflection and access to Scala types and symbols.

%package xml
Version:        %{xml_version}
Summary:        Scala 2.12 XML library
Obsoletes:      scala-compat-xml <= %{xml_version}

%description xml
The Scala 2.12 XML library provides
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
%pom_add_dep org.apache.ant:ant target/scala-compiler.pom
%pom_xpath_remove 'pom:dependency[pom:artifactId="jline"]/pom:optional' target/scala-compiler.pom

# Flink selects the ABI. Upstream compiler and XML POMs use the full release.
%mvn_compat_version 'org.scala-lang:*' 2.12 %{scala_version}

%mvn_package :scala-library library
%mvn_package :scala-reflect reflect
%mvn_package :scala-xml_2.12 xml

%build
%if %{with bootstrap}
compiler=$PWD/bootstrap
%else
compiler=%{_libexecdir}/scala/2.12/lib
%endif
bash %{SOURCE2} %{scala_version} %{xml_version} "$compiler"
for module in scala-library scala-reflect scala-compiler scalap scala-xml; do
    %mvn_artifact "target/$module.pom" "target/$module.jar"
done

%install -a
home=%{_libexecdir}/scala/2.12
jarbase=$(realpath -ms --relative-to="$home/lib" %{_javadir})
mkdir -p %{buildroot}%{_bindir} "%{buildroot}$home"/{bin,lib}
for tool in scala scalac scaladoc scalap fsc; do
    install -pm 0755 "target/bin/$tool" "%{buildroot}$home/bin/"
    ln -s "$(realpath -ms --relative-to=%{_bindir} "$home/bin/$tool")" "%{buildroot}%{_bindir}/$tool-2.12"
done
for module in scala-compiler scala-library scala-reflect scalap; do
    ln -s "$jarbase/%{name}/$module-2.12.jar" "%{buildroot}$home/lib/$module.jar"
done
ln -s "$jarbase/%{name}/scala-xml_2.12.jar" "%{buildroot}$home/lib/scala-xml.jar"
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
%{_libexecdir}/scala/2.12
%{_bindir}/scala-2.12
%{_bindir}/scalac-2.12
%{_bindir}/scaladoc-2.12
%{_bindir}/scalap-2.12
%{_bindir}/fsc-2.12

%files library -f .mfiles-library
%license scala-%{scala_version}/LICENSE scala-%{scala_version}/NOTICE

%files reflect -f .mfiles-reflect
%license scala-%{scala_version}/LICENSE scala-%{scala_version}/NOTICE

%files xml -f .mfiles-xml
%license scala-xml-%{xml_version}/LICENSE scala-xml-%{xml_version}/NOTICE

%changelog
%autochangelog
