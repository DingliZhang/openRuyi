# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream RoaringBitmap

Name:           roaringbitmap
Version:        1.6.31
Release:        %autorelease
Summary:        Compressed bitmaps for Java
License:        Apache-2.0
URL:            https://github.com/RoaringBitmap/RoaringBitmap
VCS:            git:https://github.com/RoaringBitmap/RoaringBitmap.git
#!RemoteAsset:  sha256:bd0945ec658e40839bc3e6201a267f37ccaa421458843fc8ba06823e172d5c99
Source0:        https://codeload.github.com/RoaringBitmap/RoaringBitmap/tar.gz/refs/tags/%{version}#/%{upstream}-%{version}.tar.gz
#!RemoteAsset:  sha256:040a14ea9ff6a7fd73ef7aa4a0b6ee9b6ea153da3223a94e816d2b8d0eafaba0
Source1:        https://maven.aliyun.com/repository/central/org/roaringbitmap/%{upstream}/%{version}/%{upstream}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.esotericsoftware:kryo)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.openjdk.jol:jol-core)

%description
RoaringBitmap provides compressed sets of integers with efficient set
operations, serialization and memory-mapped access.

%prep
%autosetup -n %{upstream}-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
mv roaringbitmap/src .
cp %{SOURCE1} pom.xml
# Restore the test dependencies from the upstream Gradle project.
%pom_add_dep com.esotericsoftware:kryo::test
%pom_add_dep com.fasterxml.jackson.core:jackson-databind::test
%pom_add_dep com.google.guava:guava::test
%pom_add_dep org.apache.commons:commons-lang3::test
%pom_add_dep org.assertj:assertj-core::test
%pom_add_dep org.junit.jupiter:junit-jupiter::test
%pom_add_dep org.openjdk.jol:jol-core::test
%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <argLine>-Xmx2g</argLine>
    <includes><include>**/*.java</include></includes>
  </configuration>'
mv src/main/java/module-info.java .

%build -a
# Match the Java 8 library, Java 9 module descriptor and Java 11 ArraysShim.
javac --release 9 --patch-module roaringbitmap=target/classes -d target/module module-info.java
javac --release 9 -cp target/classes -d target/java11 src/java11/java/org/roaringbitmap/ArraysShim.java
jar --update --file target/%{upstream}-%{version}.jar -C target/module module-info.class \
    --release 11 -C target/java11 .

%files -f .mfiles
%doc AUTHORS README.md
%license LICENSE

%changelog
%autochangelog
