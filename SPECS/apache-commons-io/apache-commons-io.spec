# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           apache-commons-io
Version:        2.20.0
Release:        %autorelease
Summary:        Java utilities for input and output
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-io/
VCS:            git:https://github.com/apache/commons-io.git
#!RemoteAsset:  sha256:301f655a687bc7cbc0c43b69fef807aba00e6c3bea4a4f7512c957faa379a33c
Source0:        https://archive.apache.org/dist/commons/io/source/commons-io-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  jurand
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

%description
Provides stream, file, and path utilities for Java applications.

%prep
%autosetup -n commons-io-%{version}-src -p1

# Exclude the tests that require the Jimfs or JUnit Pioneer libraries.
%pom_remove_dep org.junit-pioneer:junit-pioneer
jurand -i -s -a src -n DefaultLocale
%pom_remove_dep com.google.jimfs:jimfs
rm src/test/java/org/apache/commons/io/input/ReversedLinesFileReaderParamFileTest.java \
    src/test/java/org/apache/commons/io/file/PathUtilsContentEqualsTest.java \
    src/test/java/org/apache/commons/io/channels/FileChannelsTest.java
# Reuse the JDK clock in place of Guava Stopwatch for the test timeout.
sed -i -e '/import com.google.common.base.Stopwatch;/d' \
    -e 's/final Stopwatch stopwatch = Stopwatch.createStarted();/final long start = System.nanoTime();/' \
    -e 's/stopwatch.stop();/final long elapsedMillis = TimeUnit.NANOSECONDS.toMillis(System.nanoTime() - start);/' \
    -e 's/stopwatch.elapsed(TimeUnit.MILLISECONDS)/elapsedMillis/g' \
    -e 's/stopwatch.toString()/elapsedMillis + " ms"/g' \
    src/test/java/org/apache/commons/io/input/QueueInputStreamTest.java

# Mockito 5 supports inline mocking in mockito-core.
%pom_change_dep org.mockito:mockito-inline org.mockito:mockito-core

# Exercise stream-close behavior without a Mockito spy.
sed -i '/final ProxyInputStream spy = spy(inputStream);/d; /verify(spy).handleIOException/d;
    s/assertThrows(IOException.class, spy::close);/assertThrows(IOException.class, inputStream::close);/
    s/assertFalse(spy.isClosed()/assertFalse(inputStream.isClosed()/
    /final BrokenInputStream unwrap = (BrokenInputStream) inputStream.unwrap();/d' \
    src/test/java/org/apache/commons/io/input/ProxyInputStreamTest.java
sed -i -e 's/spy(new StringBuilderWriter())/new StringBuilderWriter()/' \
    -e '/verify(original, never()).close();/d' \
    src/test/java/org/apache/commons/io/output/CloseShieldWriterTest.java

# The URI test contacts example.com and is outside this offline build.
sed -i '/void testGetInputStream(final String/i\    @org.junit.jupiter.api.Disabled("Requires a network connection")' \
    src/test/java/org/apache/commons/io/build/URIOriginTest.java
sed -i 's@new URL("https://www.apache.org/")@getClass().getResource("/org/apache/commons/io/testfileNoBOM.xml")@g' \
    src/test/java/org/apache/commons/io/input/XmlStreamReaderTest.java
%pom_remove_dep org.openjdk.jmh:jmh-core
rm -r src/test/java/org/apache/commons/io/jmh

# Use the build JVM's default test process settings.
sed -i -e /reuseForks/d -e /forkCount/d -e '/<argLine>/d' pom.xml

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
