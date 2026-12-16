# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jython
Version:        2.7.5
Release:        %autorelease
Summary:        Python interpreter for Java applications
License:        PSF-2.0 AND CNRI-Jython AND Python-2.0
URL:            https://www.jython.org/
VCS:            git:https://github.com/jython/jython.git
#!RemoteAsset:  sha256:fca93f436d871bca775223ca859965c80a1211632b1e1e22ea14026b7f38533b
Source0:        https://codeload.github.com/jython/jython/tar.gz/refs/tags/v%{version}#/jython-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.carrotsearch:java-sizeof)
BuildRequires:  mvn(com.github.jnr:jffi)
BuildRequires:  mvn(com.github.jnr:jnr-constants)
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(com.github.jnr:jnr-netdb)
BuildRequires:  mvn(com.github.jnr:jnr-posix)
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.mysql:mysql-connector-j)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-resolver)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.netty:netty-transport-native-unix-common)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(org.antlr:antlr-complete)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.postgresql:postgresql)

%description
Jython implements Python on the Java virtual machine. The interpreter
library includes its Python 2.7 standard library and supports embedding
and scripting in Java applications such as Apache Pig.

%prep
%autosetup -n jython-%{version}

# Use the distribution's Java libraries and the Ant targets for the unshaded
# interpreter. Keep the Python standard library as source in the interpreter JAR.
find . -type f \( -name '*.jar' -o -name '*.class' -o -name '*.pyc' \) -delete
sed -i '/<path id="main.classpath">/,/<\/path>/c\        <path id="main.classpath" path="${system.classpath}"/>' build.xml
sed -e 's/@PROJECT-VERSION@/%{version}/g' -e 's/@ARTIFACT-ID@/%{name}/g' \
    maven/pom-template.xml > pom.xml

for coord in com.carrotsearch:java-sizeof com.github.jnr:jffi \
    com.github.jnr:jnr-constants com.github.jnr:jnr-ffi \
    com.github.jnr:jnr-netdb com.github.jnr:jnr-posix \
    com.google.guava:failureaccess com.google.guava:guava \
    com.ibm.icu:icu4j commons-io:commons-io io.netty:netty-buffer \
    io.netty:netty-codec io.netty:netty-common io.netty:netty-handler \
    io.netty:netty-resolver io.netty:netty-transport \
    io.netty:netty-transport-native-unix-common jline:jline \
    org.antlr:antlr-runtime org.apache.commons:commons-compress \
    org.bouncycastle:bcpkix-jdk18on org.bouncycastle:bcprov-jdk18on \
    org.ow2.asm:asm org.ow2.asm:asm-commons org.ow2.asm:asm-tree \
    org.ow2.asm:asm-util
do
    %pom_add_dep "$coord:any"
done

%build
classpath=$(xmvn-resolve -c com.carrotsearch:java-sizeof com.github.jnr:jffi \
    com.github.jnr:jnr-constants com.github.jnr:jnr-ffi \
    com.github.jnr:jnr-netdb com.github.jnr:jnr-posix \
    com.google.guava:failureaccess com.google.guava:guava \
    com.ibm.icu:icu4j com.mysql:mysql-connector-j commons-io:commons-io \
    io.netty:netty-buffer io.netty:netty-codec io.netty:netty-common \
    io.netty:netty-handler io.netty:netty-resolver \
    io.netty:netty-transport io.netty:netty-transport-native-unix-common \
    jakarta.servlet:jakarta.servlet-api jline:jline \
    org.antlr:antlr-complete org.antlr:antlr-runtime org.apache.ant:ant \
    org.apache.commons:commons-compress org.bouncycastle:bcpkix-jdk18on \
    org.bouncycastle:bcprov-jdk18on org.ow2.asm:asm \
    org.ow2.asm:asm-commons org.ow2.asm:asm-tree org.ow2.asm:asm-util \
    org.postgresql:postgresql)
ant -Dsystem.classpath="$classpath" -Djython.version=%{version} jar copy-lib
rm -rf dist/Lib/test dist/Lib/lib2to3/tests
jar --update --file dist/jython-dev.jar -C dist Lib
%mvn_artifact pom.xml dist/jython-dev.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt dist/LICENSE_CPython.txt

%changelog
%autochangelog
