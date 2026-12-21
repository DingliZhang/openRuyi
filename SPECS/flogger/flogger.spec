# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           flogger
Version:        0.9
Release:        %autorelease
Summary:        Fluent logging API for Java
License:        Apache-2.0
URL:            https://github.com/google/flogger
VCS:            git:https://github.com/google/flogger.git
#!RemoteAsset:  sha256:a61101a34de9ef4964d45dca0cd9000c20e268a0098e7c73793daf286348b0ce
Source0:        https://codeload.github.com/google/flogger/tar.gz/refs/tags/flogger-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:7c88ae712446bfb0505b6ee8c2599e0edd2541414c9d7fb3cd692f46ec1d147d
Source1:        https://maven.aliyun.com/repository/central/com/google/flogger/flogger/%{version}/flogger-%{version}.pom
#!RemoteAsset:  sha256:0cc7895ef3d45b209f6a641b0a0ed457c1e6c9ddc31eb31d84a833e2ec6627c9
Source2:        https://maven.aliyun.com/repository/central/com/google/flogger/flogger-system-backend/%{version}/flogger-system-backend-%{version}.pom
#!RemoteAsset:  sha256:2eeddffc0f2e5e07f9fae9e40f02b9dc01c92597c4ad80c036f84891528e0920
Source3:        https://maven.aliyun.com/repository/central/com/google/flogger/google-extensions/%{version}/google-extensions-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
Flogger provides a fluent logging interface, its JDK logging backend
and the Google extensions used by cloud client libraries.

%prep
%autosetup -n flogger-flogger-%{version}
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.flogger</groupId>
  <artifactId>flogger-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>api</module>
    <module>system-backend</module>
    <module>google</module>
  </modules>
</project>
EOF
%mvn_package :flogger-reactor __noinstall
# The Bazel targets share the source tree but publish separate JARs.
dest=system-backend/src/main/java/com/google/common/flogger/backend
mkdir -p "$dest"
mv api/src/main/java/com/google/common/flogger/backend/system "$dest/"
cp -p %{SOURCE1} api/pom.xml
cp -p %{SOURCE2} system-backend/pom.xml
cp -p %{SOURCE3} google/pom.xml

# Current JDKs expose the upstream StackWalker implementation in place
# of the Java 8 implementation built against sun.misc.SharedSecrets.
rm api/src/main/java/com/google/common/flogger/util/JavaLangAccessStackGetter.java
# Use the declaration annotation provided by JSR 305.
%pom_change_dep -r org.checkerframework:checker-compat-qual com.google.code.findbugs:jsr305:any
find api system-backend google -path '*/src/main/*.java' -exec sed -i \
    -e 's/org\.checkerframework\.checker\.nullness\.compatqual\.NullableDecl/javax.annotation.Nullable/' \
    -e 's/@NullableDecl/@Nullable/g' {} +

%pom_add_dep com.google.errorprone:error_prone_annotations:any:provided api google

%build -p
# Use the upstream Bazel code generator for runtime provider selection.
asm=%{_javadir}/objectweb-asm/asm.jar
mkdir -p generator api/target/classes
javac --release 11 -cp "$asm" -d generator \
    api/platformprovider/main/java/com/google/common/flogger/backend/PlatformProviderGenerator.java
java -cp "generator:$asm" com.google.common.flogger.backend.PlatformProviderGenerator generator/provider.jar
(cd api/target/classes && jar -xf ../../../generator/provider.jar com)

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
