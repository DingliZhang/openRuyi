# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global compat_version 2.12.21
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
#!RemoteAsset:  sha256:2f77be2791275ba2b5d5309e8222e38d613b72bbd317981ca64f64c991257a1d
Source1:        https://codeload.github.com/scala/scala/tar.gz/refs/tags/v%{compat_version}#/scala-v%{compat_version}.tar.gz
#!RemoteAsset:  sha256:9d7f38f03592b42cec5cafa037808b67114a16ebc92ecebff1f34fe3f6eaae13
Source2:        https://codeload.github.com/scala/scala-xml/tar.gz/refs/tags/v%{xml_version}#/scala-xml-v%{xml_version}.tar.gz
# The upstream SBT build publishes Maven metadata for each binary interface.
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
#!RemoteAsset:  sha256:f0cb22adb1668ede4b19e273096e9d97cd35f9864c7f28b5a2e5c21e08ca6847
Source20:       %{maven_repo}/scala-library/%{compat_version}/scala-library-%{compat_version}.pom
#!RemoteAsset:  sha256:66dc35aa4123efd8a550b963d82fdfa2bad17878d627647e39967acb4b7b4167
Source21:       %{maven_repo}/scala-reflect/%{compat_version}/scala-reflect-%{compat_version}.pom
#!RemoteAsset:  sha256:4253340c4791b50e487ebebc35832e412279a6a6743d92948904166147fbeaea
Source22:       %{maven_repo}/scala-compiler/%{compat_version}/scala-compiler-%{compat_version}.pom
#!RemoteAsset:  sha256:99010e7011c711777202147380baa0763675269ae0c2670b697df0c662bba3c9
Source23:       %{maven_repo}/scalap/%{compat_version}/scalap-%{compat_version}.pom
#!RemoteAsset:  sha256:075a532752a3d9ac84f9f59bf42901e927d3db755fbaad8a0463ffafd0d4d8c7
Source24:       %{maven_repo}/modules/scala-xml_2.12/%{xml_version}/scala-xml_2.12-%{xml_version}.pom
Source30:       build-scala.sh
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  scala212-bootstrap
BuildRequires:  scala213-bootstrap
BuildRequires:  mvn(io.github.java-diff-utils:java-diff-utils)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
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
Version:        %{scala_version}
Summary:        Scala 2.13 standard library

%description library
The Scala 2.13 standard library provides
the collections, types and runtime support for Scala programs.

%package reflect
Version:        %{scala_version}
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

%package compat
Version:        %{compat_version}
Summary:        Scala 2.12 compiler and interactive shell

%description compat
Compiler and tools for projects targeting the Scala 2.12 binary interface.

%package compat-library
Version:        %{compat_version}
Summary:        Scala 2.12 standard library

%description compat-library
The Scala 2.12 standard library provides
the collections, types and runtime support for Scala programs.

%package compat-reflect
Version:        %{compat_version}
Summary:        Scala 2.12 reflection library

%description compat-reflect
The Scala 2.12 reflection library provides
runtime reflection and access to Scala types and symbols.

%package compat-xml
Version:        %{xml_version}
Summary:        Scala 2.12 XML library

%description compat-xml
The Scala 2.12 XML library provides
XML literals, parsers, serializers and an XML document model.

%prep
%setup -q -c -n scala-%{scala_version} -a 1 -a 2
# Keep only source files as build inputs. The release contains sbt fixtures.
find scala-* -name '*.jar' -delete
mkdir -p target/2.13
cp -p %{SOURCE10} target/2.13/scala-library.pom
cp -p %{SOURCE11} target/2.13/scala-reflect.pom
cp -p %{SOURCE12} target/2.13/scala-compiler.pom
cp -p %{SOURCE13} target/2.13/scalap.pom
cp -p %{SOURCE14} target/2.13/scala-xml.pom
mkdir -p target/2.12
cp -p %{SOURCE20} target/2.12/scala-library.pom
cp -p %{SOURCE21} target/2.12/scala-reflect.pom
cp -p %{SOURCE22} target/2.12/scala-compiler.pom
cp -p %{SOURCE23} target/2.12/scalap.pom
cp -p %{SOURCE24} target/2.12/scala-xml.pom
# Resolve the packaged ASM and terminal libraries on the compiler class path.
%pom_add_dep org.scala-lang.modules:scala-asm target/2.12/scala-compiler.pom target/2.13/scala-compiler.pom
%pom_add_dep org.apache.ant:ant target/2.12/scala-compiler.pom
%pom_xpath_remove 'pom:dependency[pom:artifactId="jline"]/pom:optional' target/2.12/scala-compiler.pom
%pom_xpath_remove 'pom:dependency[pom:artifactId="jline"]/pom:classifier' target/2.13/scala-compiler.pom
%pom_change_dep org.jline:jline org.jline:jline-reader target/2.13/scala-compiler.pom
%pom_add_dep org.jline:jline-terminal target/2.13/scala-compiler.pom
%pom_add_dep org.jline:jline-builtins target/2.13/scala-compiler.pom
%pom_add_dep org.jline:jline-terminal-jni::runtime target/2.13/scala-compiler.pom

# Keep the ABI selector first for stable paths. The exact release also has
# to resolve when XMvn processes dependencies in the published 2.12 POMs.
%mvn_compat_version 'org.scala-lang:*:*::%{compat_version}' 2.12 %{compat_version}
%mvn_package :scala-compiler:*::%{compat_version} compat
%mvn_package :scalap:*::%{compat_version} compat
%mvn_package :scala-library:*::%{compat_version} compat-library
%mvn_package :scala-reflect:*::%{compat_version} compat-reflect
%mvn_package :scala-library:*::%{scala_version} library
%mvn_package :scala-reflect:*::%{scala_version} reflect
%mvn_package :scala-xml_2.12 compat-xml
%mvn_package :scala-xml_2.13 xml

%build
bash %{SOURCE30} %{scala_version} %{xml_version}
bash %{SOURCE30} %{compat_version} %{xml_version}
for line in 2.13 2.12; do
    for module in scala-library scala-reflect scala-compiler scalap scala-xml; do
        %mvn_artifact "target/$line/$module.pom" "target/$line/final/$module.jar"
    done
done

%install -a
mkdir -p %{buildroot}%{_bindir}
for line in 2.13 2.12; do
    suffix=
    if [ "$line" = 2.12 ]; then
        suffix=-2.12
    fi
    home=%{_libexecdir}/scala/$line
    jarbase=$(realpath -ms --relative-to="$home/lib" %{_javadir})
    mkdir -p "%{buildroot}$home"/{bin,lib}
    for tool in scala scalac scaladoc scalap fsc; do
        install -pm 0755 "target/$line/bin/$tool" "%{buildroot}$home/bin/"
        ln -s "$(realpath -ms --relative-to=%{_bindir} "$home/bin/$tool")" "%{buildroot}%{_bindir}/$tool$suffix"
    done
    for module in scala-compiler scala-library scala-reflect scalap; do
        ln -s "$jarbase/scala/$module$suffix.jar" "%{buildroot}$home/lib/$module.jar"
    done
    if [ "$line" = 2.12 ]; then
        ln -s "$jarbase/scala/scala-xml_2.12.jar" "%{buildroot}$home/lib/scala-xml.jar"
    fi
    tr ':' '\n' < "target/$line/deps" | while read -r jar; do
        ln -s "$(realpath -ms --relative-to="$home/lib" "$jar")" "%{buildroot}$home/lib/"
    done
done

%check
top=$PWD
cd scala-xml-%{xml_version}
for line in 2.13 2.12; do
    out="$top/target/$line/final"
    compilerCp="$out/*:$(cat "$top/target/$line/deps")"
    testcp=$(xmvn-resolve -c junit:junit org.hamcrest:hamcrest xerces:xercesImpl org.apache.commons:commons-lang3)
    mkdir -p "$out/test-classes"
    cp -a jvm/src/test/resources/. "$out/test-classes/"
    find {shared,jvm}/src/test/{scala,scala-2.x} -name '*.scala' -print | LC_ALL=C sort > "$out/xml-test.sources"
    java -Xmx2g -XX:ActiveProcessorCount=4 -cp "$compilerCp" scala.tools.nsc.Main -Xxml:coalescing -release:8 -encoding UTF-8 \
        -classpath "$compilerCp:$testcp" -d "$out/test-classes" @"$out/xml-test.sources"
    classes=$(cd "$out/test-classes" && find . \( -name '*Test.class' -o -name '*TestJVM.class' -o -name "*Test*2x.class" -o -name CompilerErrors.class \) \
        -not -name '*$*' | sed -e 's|^./||' -e 's|/|.|g' -e 's|\.class$||' | LC_ALL=C sort)
    java -Xmx2g -XX:ActiveProcessorCount=4 -cp "$out/test-classes:$compilerCp:$testcp" org.junit.runner.JUnitCore $classes
done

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

%files compat -f .mfiles-compat
%doc scala-%{compat_version}/README.md
%license scala-%{compat_version}/LICENSE scala-%{compat_version}/NOTICE
%dir %{_libexecdir}/scala
%{_libexecdir}/scala/2.12
%{_bindir}/scala-2.12
%{_bindir}/scalac-2.12
%{_bindir}/scaladoc-2.12
%{_bindir}/scalap-2.12
%{_bindir}/fsc-2.12

%files compat-library -f .mfiles-compat-library
%license scala-%{compat_version}/LICENSE scala-%{compat_version}/NOTICE

%files compat-reflect -f .mfiles-compat-reflect
%license scala-%{compat_version}/LICENSE scala-%{compat_version}/NOTICE

%files compat-xml -f .mfiles-compat-xml
%license scala-xml-%{xml_version}/LICENSE scala-xml-%{xml_version}/NOTICE

%changelog
%autochangelog
