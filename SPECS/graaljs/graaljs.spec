# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           graaljs
Version:        23.1.2
Release:        %autorelease
Summary:        GraalVM JavaScript engine for the Java platform
License:        UPL-1.0 AND MIT
URL:            https://github.com/oracle/graaljs
VCS:            git:https://github.com/oracle/graaljs.git
#!RemoteAsset:  sha256:6f484e0f0575d13e73476acc16903eefb639ada33f82abfb428129d7f99759dd
Source0:        https://codeload.github.com/oracle/graaljs/tar.gz/refs/tags/vm-%{version}#/graaljs-%{version}.tar.gz
#!RemoteAsset:  sha256:acff996be9f7191eb1f62a2cf70831ebc2a6879dfc5611875dd111b29e0f0d7f
Source1:        https://maven.aliyun.com/repository/central/org/graalvm/js/js-language/%{version}/js-language-%{version}.pom
#!RemoteAsset:  sha256:bd687c2afbb89dc923c80c757dba0bf6fda3607129c043b5acdd3222246757ed
Source2:        https://maven.aliyun.com/repository/central/org/graalvm/js/js-scriptengine/%{version}/js-scriptengine-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.graalvm.polyglot:polyglot)
BuildRequires:  mvn(org.graalvm.regex:regex)
BuildRequires:  mvn(org.graalvm.truffle:truffle-api)
BuildRequires:  mvn(org.graalvm.truffle:truffle-dsl-processor)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
GraalJS implements ECMAScript on Truffle. The language and Java scripting
engine allow Java applications to load and evaluate JavaScript using the
Polyglot API or the standard javax.script interface.

%prep
%autosetup -n graaljs-vm-%{version}

mkdir js-language js-scriptengine
cp -p %{SOURCE1} js-language/pom.xml
cp -p %{SOURCE2} js-scriptengine/pom.xml
%pom_change_dep org.graalvm.shadowed:icu4j com.ibm.icu:icu4j:any js-language

%build
classpath=$(build-classpath graal-sdk objectweb-asm/asm objectweb-asm/asm-commons \
    jcodings/jcodings antlr4/antlr4-runtime icu4j/icu4j)
src=graal-js/src/com.oracle.truffle.js
mkdir js-factory js-language/classes js-scriptengine/classes

# mx runs both the JavaScript node factory generator and the Truffle DSL
# processor when compiling the JavaScript implementation.
find "$src".{annotations,codec,factory.processor}/src -name '*.java' | sort > factory.src
javac --release 17 -cp "$classpath" -d js-factory @factory.src
cp -a "$src".factory.processor/src/META-INF js-factory/
find "$src"{,.annotations,.runtime.doubleconv,.parser,.codec}/src \
    graal-js/src/com.oracle.js.parser/src -name '*.java' | sort > language.src
xargs sed -i 's/org\.graalvm\.shadowed\.com\.ibm\.icu\./com.ibm.icu./g' < language.src
javac --release 17 -cp "$classpath" -processorpath "js-factory:$classpath" \
    -d js-language/classes @language.src
cp -a "$src"/src/META-INF "$src".parser/src/META-INF js-language/classes/
cp -a "$src"/src/com/oracle/truffle/js/runtime/resources js-language/classes/com/oracle/truffle/js/runtime/
jar --create --file js-language.jar -C js-language/classes .

find "$src".scriptengine/src -name '*.java' | sort > engine.src
javac --release 17 -cp "$classpath" -d js-scriptengine/classes @engine.src
cp -a "$src".scriptengine/src/META-INF js-scriptengine/classes/
jar --create --file js-scriptengine.jar -C js-scriptengine/classes .
%mvn_artifact js-language/pom.xml js-language.jar
%mvn_artifact js-scriptengine/pom.xml js-scriptengine.jar

%install
%mvn_install

%files -f .mfiles
%doc graal-js/README.md
%license graal-js/LICENSE_GRAALJS graal-js/THIRD_PARTY_LICENSE_GRAALJS.txt

%changelog
%autochangelog
