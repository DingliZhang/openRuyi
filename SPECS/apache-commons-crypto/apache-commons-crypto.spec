# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-crypto
Version:        1.2.0
Release:        %autorelease
Summary:        Apache Commons Crypto cipher and stream APIs for Java
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-crypto/
VCS:            git:https://github.com/apache/commons-crypto.git
#!RemoteAsset:  sha256:a6ad5165c3e8e9a417fa0e49c5cd55b9b5833c183657cd557b01b5dd5ef8ec61
Source0:        https://codeload.github.com/apache/commons-crypto/tar.gz/refs/tags/rel/commons-crypto-%{version}#/commons-crypto-rel-commons-crypto-%{version}.tar.gz
BuildSystem:    maven

# Support the OpenSSL 4 provider API in the JNI and JNA backends.
Patch0:         2000-openssl4.patch
# Allow loading the preinstalled JNI library.
Patch1:         2001-system-jni.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DbuildNumber.skip=true
BuildOption(build):  -DargLine=-Djava.library.path=target:%{_libdir}

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  openssl-devel >= 4
# The JNI loader opens libcrypto at runtime.
Requires:       openssl%{?_isa} >= 4

# Commons Crypto loads its OpenSSL bridge through NativeCodeLoader.
%global __provides_exclude_from ^%{_libdir}/libcommons-crypto[.]so$

%description
Apache Commons Crypto provides Java cipher, random number and stream APIs.
It can use the JCE implementation or access OpenSSL through JNI and JNA.

%prep
%autosetup -p1 -n commons-crypto-rel-commons-crypto-%{version}
# Only cipher tests use JAXB DatatypeConverter.
%pom_change_dep com.sun.xml.bind:jaxb-impl javax.xml.bind:jaxb-api:any:test
%pom_xpath_inject pom:manifestEntries "<Automatic-Module-Name>org.apache.commons.crypto</Automatic-Module-Name>"
sed -i 's/"libcrypto.so"/"libcrypto.so.4"/' lib/include/config.h

# Ant's built-in exec task is sufficient to invoke the upstream Makefile.
%pom_xpath_remove 'pom:plugin[pom:artifactId="maven-antrun-plugin"]/pom:dependencies'
%pom_xpath_remove 'pom:target[@name="make"]/pom:taskdef'
# Build a separate JNI library with the distribution flags and JDK headers.
%pom_xpath_inject 'pom:exec[@executable="make"]' '
  <env key="JAVA_HOME" value="%{java_home}"/>
  <arg value="NATIVE_TARGET_DIR=target"/>
  <arg value="LIBNAME=libcommons-crypto.so"/>
  <arg value="CC=%{__cc}"/>
  <arg value="CXX=%{__cc}"/>
  <arg value="CFLAGS=%{build_cflags} -std=gnu11 -fPIC -fvisibility=hidden -Ilib/include -I%{java_home}/include -I%{java_home}/include/linux -Itarget/jni-classes -Isrc/main/native/org/apache/commons/crypto"/>
  <arg value="CXXFLAGS="/>
  <arg value="LINKFLAGS=%{build_ldflags} -shared -ldl"/>
  <arg value="STRIP=:"/>'

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_remove_plugin :apache-rat-plugin
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# Use the JDK tools directly for the parent's multi-release descriptor.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'

%build -a
module_path=$(xmvn-resolve net.java.dev.jna:jna)
output=target/commons-crypto-%{version}.jar
jdeps --multi-release 9 --module-path "$module_path" --generate-module-info target/module-src "$output"
descriptor=target/module-src/org.apache.commons.crypto/versions/9/module-info.java
javac --release 9 --module-path "$module_path" --patch-module org.apache.commons.crypto=target/classes \
    -d target/module "$descriptor"
jar --update --file "$output" --release 9 -C target/module module-info.class

%install -a
install -Dpm 0755 target/libcommons-crypto.so %{buildroot}%{_libdir}/libcommons-crypto.so

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt
%{_libdir}/libcommons-crypto.so

%changelog
%autochangelog
