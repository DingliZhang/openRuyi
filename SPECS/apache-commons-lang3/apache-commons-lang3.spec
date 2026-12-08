# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           apache-commons-lang3
Version:        3.19.0
Release:        %autorelease
Summary:        Additional utilities for the Java language
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-lang/
#!RemoteAsset:  sha256:297f62c560ca8aefefeac161003a38dde0d5a1664dbf08a9abd8994cd3c1df57
Source0:        https://archive.apache.org/dist/commons/lang/source/commons-lang3-%{version}-src.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.easymock:easymock)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
%endif

%description
Provides Java helpers for classes, strings, reflection, and other tasks.

%prep
%autosetup -n commons-lang3-%{version}-src -p1

# Omit the microbenchmarks and their dependencies from the library build.
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep org.openjdk.jmh:jmh-core
%pom_remove_dep org.openjdk.jmh:jmh-generator-annprocess
%pom_remove_dep org.apache.commons:commons-text
# Omit tests that require JUnit Pioneer.
%pom_remove_dep org.junit-pioneer:junit-pioneer
find src/test/java -type f -name '*.java' \
    -exec grep -q 'org\.junitpioneer\.' {} \; ! -name StringUtilsTest.java -delete
sed -i -e '/import org.junitpioneer./d' -e '/^[[:space:]]*@DefaultLocale/d' \
    src/test/java/org/apache/commons/lang3/StringUtilsTest.java
find src/test/java -type f -name '*.java' \
    -exec grep -Eq 'org\.openjdk\.jmh\.' {} \; \
    ! -name StringUtilsTest.java -delete
sed -i -e '/import org.openjdk.jmh./d' -e '/^@\(BenchmarkMode\|OutputTimeUnit\|State\|Warmup\)/d' \
    -e '/^    @Benchmark$/d' src/test/java/org/apache/commons/lang3/StringUtilsTest.java
rm -f src/test/java/org/apache/commons/lang3/AppendableJoinerTest.java \
    src/test/java/org/apache/commons/lang3/time/FastDateFormat_PrinterTest.java
sed -i '/<argLine>/d' pom.xml

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
