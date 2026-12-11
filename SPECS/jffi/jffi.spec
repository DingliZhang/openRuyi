# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jffi
Version:        1.3.13
Release:        %autorelease
Summary:        Java Foreign Function Interface
License:        Apache-2.0 OR LGPL-3.0-or-later
URL:            https://github.com/jnr/jffi
VCS:            git:https://github.com/jnr/jffi.git
#!RemoteAsset:  sha256:299a1656b7ca35593623160f5bca988ea773c49480eb33d495256f46ccfc655d
Source0:        https://codeload.github.com/jnr/jffi/tar.gz/refs/tags/jffi-%{version}#/jffi-%{version}-source.tar.gz
BuildSystem:    maven
BuildOption(build):  -j -f

BuildRequires:  ant
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  pkgconfig(libffi)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

Requires:       libffi%{?_isa}

%description
JFFI invokes native functions and implements native callbacks from Java.
The Java archives include the native classifier for this system architecture.

%prep
%autosetup -n jffi-jffi-%{version}
rm -rf archive

# Generate version sources and JNI headers before GNU make builds the stub.
%pom_xpath_remove pom:parent
%pom_remove_plugin :maven-antrun-plugin
sed -i 's/name="-generate-version-source"/name="generate-version-source"/' version.xml

%build -p
%set_build_flags
jdk_home=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")
ant -f version.xml -Dbuild.dir="$PWD/target" -Dbuild.classes.dir="$PWD/target/header-classes" generate-version-source
mkdir -p target/native-build
find src/main/java target/java -name '*.java' -print | LC_ALL=C sort > target/header-sources
"$jdk_home/bin/javac" -source 8 -target 8 -encoding UTF-8 -h target/native-build \
    -d target/header-classes @target/header-sources
%make_build -f jni/GNUmakefile JAVA_HOME="$jdk_home" SRC_DIR="$PWD/jni" \
    BUILD_DIR="$PWD/target/native-build" VERSION=1.2 USE_SYSTEM_LIBFFI=1 WERROR=
install -Dpm0755 target/native-build/libjffi-1.2.so target/jni/%{_arch}-Linux/libjffi-1.2.so

%mvn_compat_version 'com.github.jnr:jffi' %{version}

%check
jar tf target/jffi-%{version}-native.jar > target/native-contents
grep -Fx 'jni/%{_arch}-Linux/libjffi-1.2.so' target/native-contents
java -cp target/jffi-%{version}.jar:target/jffi-%{version}-native.jar com.kenai.jffi.Main > target/native-check.log
cat target/native-check.log
grep -F 'JNI version=' target/native-check.log

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
