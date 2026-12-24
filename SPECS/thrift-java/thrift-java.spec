# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Hive and Spark require the javax.servlet and HttpClient 4 transport APIs.
Name:           thrift-java
Version:        0.18.1
Release:        %autorelease
Summary:        Apache Thrift Java runtime and matching code generator
License:        Apache-2.0
URL:            https://thrift.apache.org/
VCS:            git:https://github.com/apache/thrift.git
#!RemoteAsset:  sha256:9cea30b9700153329ae1926cc05a20bbe3e8451ae270b0c8c5c5fe9929924cb3
Source0:        https://codeload.github.com/apache/thrift/tar.gz/refs/tags/v%{version}#/thrift-v%{version}.tar.gz
# Backport the upstream Java UUID type ID and network byte order fixes.
Patch0:         0001-THRIFT-5653-java-uuid-tag.patch
# Encode Java UUID values in the byte order required by the Thrift protocol.
Patch1:         0002-THRIFT-5925-java-uuid-data.patch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  bison
BuildRequires:  cmake
BuildRequires:  flex
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Thrift Java library provides protocols, transports, client and server
implementations for applications using the Apache Thrift interface
definition language.

%package compiler
Summary:        Thrift code generator for the Java runtime

%description compiler
This compiler generates Java bindings for the matching Thrift runtime.
It provides only the Java backend and can coexist with the system Thrift
compiler.

%package fb303
BuildArch:      noarch
Summary:        Java service interfaces for Facebook's Thrift monitoring API

%description fb303
The FB303 service defines status queries, counters and common operations
for Thrift services. This package includes the Java client, processor and
base implementation.

%prep
%autosetup -p1 -n thrift-%{version}
cat > pom.xml <<'POM'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.thrift</groupId>
  <artifactId>thrift-java-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>lib/java</module>
    <module>contrib/fb303/java</module>
  </modules>
</project>
POM
%mvn_package :thrift-java-reactor __noinstall

# The published 0.18.1 POM has no dependencies. Use the six production
# dependencies defined by upstream in lib/java/gradle/environment.gradle.
cat > lib/java/pom.xml <<'POM'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.thrift</groupId>
  <artifactId>libthrift</artifactId>
  <version>%{version}</version>
</project>
POM
%pom_add_dep org.slf4j:slf4j-api lib/java
%pom_add_dep org.apache.httpcomponents:httpclient lib/java
%pom_add_dep org.apache.httpcomponents:httpcore lib/java
%pom_add_dep javax.servlet:javax.servlet-api lib/java
%pom_add_dep javax.annotation:javax.annotation-api lib/java
%pom_add_dep org.apache.commons:commons-lang3 lib/java
%pom_xpath_inject pom:project '<build/>' lib/java
%pom_add_plugin org.apache.felix:maven-bundle-plugin lib/java '
  <executions><execution><phase>process-classes</phase><goals><goal>manifest</goal></goals></execution></executions>
  <configuration><instructions>
    <Automatic-Module-Name>org.apache.thrift</Automatic-Module-Name>
    <Bundle-SymbolicName>org.apache.thrift</Bundle-SymbolicName>
    <Bundle-ActivationPolicy>lazy</Bundle-ActivationPolicy>
    <Export-Package>org.apache.thrift.*;version="%{version}"</Export-Package>
    <_noextraheaders>true</_noextraheaders>
  </instructions></configuration>'
%pom_add_plugin :maven-jar-plugin lib/java '
  <configuration><archive>
    <manifestFile>${project.build.outputDirectory}/META-INF/MANIFEST.MF</manifestFile>
  </archive></configuration>'

# Build both parts of the upstream FB303 Ant target from the same release.
fb=contrib/fb303/java
cat > "$fb/pom.xml" <<'POM'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.thrift</groupId>
  <artifactId>libfb303</artifactId>
  <version>%{version}</version>
</project>
POM
%pom_add_dep org.apache.thrift:libthrift:%{version} "$fb"
%mvn_package :libfb303 fb303

%build -p
# Newer Thrift compilers emit ProcessFunction with three type parameters.
# Generate FB303 with the matching compiler, enabling only the Java backend.
options=()
for lang in $(sed -n 's/^THRIFT_ADD_COMPILER(\([a-z0-9_]*\) .*/\1/p' compiler/cpp/CMakeLists.txt); do
    if [ "$lang" != java ]; then
        options+=("-DTHRIFT_COMPILER_${lang^^}=OFF")
    fi
done
cmake -S . -B native -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DBUILD_LIBRARIES=OFF -DBUILD_TESTING=OFF -DBUILD_TUTORIALS=OFF \
    -DWITH_CPP=OFF -DWITH_C_GLIB=OFF -DWITH_JAVA=OFF -DWITH_PYTHON=OFF \
    -DWITH_AS3=OFF -DWITH_NODEJS=OFF -DWITH_JAVASCRIPT=OFF "${options[@]}"
cmake --build native --parallel %{_smp_build_ncpus} --target thrift-compiler
src=contrib/fb303/java/src/main/java
mkdir -p "$src"
native/compiler/cpp/bin/thrift --gen java:generated_annotations=suppress -out "$src" contrib/fb303/if/fb303.thrift
mv contrib/fb303/java/src/FacebookBase.java "$src/com/facebook/fb303/"

%install -a
install -Dpm 0755 native/compiler/cpp/bin/thrift %{buildroot}%{_libexecdir}/thrift-java/thrift

%files -f .mfiles
%doc lib/java/README.md
%license LICENSE NOTICE

%files compiler
%license LICENSE NOTICE
%{_libexecdir}/thrift-java/

%files fb303 -f .mfiles-fb303
%doc contrib/fb303/README.md
%license contrib/fb303/LICENSE NOTICE

%changelog
%autochangelog
