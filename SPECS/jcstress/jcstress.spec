# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Fetch build and test artifacts through the Maven Central mirror used by OBS.
%global maven_central_mirror https://maven.aliyun.com/repository/central
%global jcstress_home %{_datadir}/jcstress
%global jna_classpath %{_datadir}/java/jna.jar:%{_datadir}/java/jna-platform.jar
%global source_commit 1120d412dd0a09d0cb4f7fa00de2a40057b8ed90

Name:           jcstress
Version:        0.16
Release:        %autorelease
Summary:        Java concurrency stress tests
License:        GPL-2.0-only WITH Classpath-exception-2.0 AND MIT
URL:            https://github.com/openjdk/jcstress
VCS:            git:https://github.com/openjdk/jcstress.git
#!RemoteAsset:  sha256:fdca9bbea62af9b6fb79833f51926057d0ecfab0926fa7d64ead2ee22d9a6634
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        build-jcstress.sh
#!RemoteAsset:  sha256:ae4e6e10d59d0a1500317764b21881ad883f8550e33c66e6142f7032c6fb566c
Source2:        %{maven_central_mirror}/org/ow2/asm/asm/9.11.1/asm-9.11.1.jar
#!RemoteAsset:  sha256:3fcfbe3203c2ea521bf7640484fd35d6303186ea2e08e72f032d640ca067ffda
Source3:        %{maven_central_mirror}/net/sf/jopt-simple/jopt-simple/4.6/jopt-simple-4.6.jar
#!RemoteAsset:  sha256:de16d5c8489729a8512f1a02fbd81f58f89249b72066987da4cc5c87ecb9f72d
Source4:        %{maven_central_mirror}/com/google/jimfs/jimfs/1.2/jimfs-1.2.jar
#!RemoteAsset:  sha256:ea0b5a62b707482eee5cf305c8f35ef91cf4ceaff504f011a5c49c41355f5781
Source5:        %{maven_central_mirror}/com/google/guava/guava/30.1-android/guava-30.1-android.jar
#!RemoteAsset:  sha256:a171ee4c734dd2da837e4b16be9df4661afab72a41adaf31eb84dfdaf936ca26
Source6:        %{maven_central_mirror}/com/google/guava/failureaccess/1.0.1/failureaccess-1.0.1.jar

BuildArch:      noarch
BuildRequires:  bash
BuildRequires:  hamcrest
BuildRequires:  java-devel
BuildRequires:  jna
BuildRequires:  jna-platform
BuildRequires:  junit

Provides:       bundled(jopt-simple) = 4.6

Requires:       java-headless
Requires:       jna
Requires:       jna-platform

%description
JCStress is an OpenJDK test harness for examining concurrency behavior
in Java virtual machines, class libraries, and hardware. It includes the
harness, sample tests, and the generated stress test suite.

%prep
%autosetup

%build
bash %{SOURCE1} %{SOURCE2} "%{SOURCE3}:%{jna_classpath}"
build_time=$(date -u -d "@${SOURCE_DATE_EPOCH:-$(stat -c %%Y README.md)}" +%%Y-%%m-%%dT%%H:%%M:%%SZ)
cat > build-rpm/manifest.mf <<EOF
Implementation-Title: Java Concurrency Stress Tests
Implementation-Version: %{version}
Implementation-Build: %{source_commit}
Built-By: openRuyi
Build-Jdk: $(javac -version | cut -d ' ' -f2)
Build-Time: $build_time
EOF
jar --create --file build-rpm/jcstress-core.jar --manifest build-rpm/manifest.mf -C build-rpm/core .
jar --create --file build-rpm/jcstress-tests.jar -C build-rpm/tests .

%install
install -Dpm 0644 build-rpm/jcstress-core.jar %{buildroot}%{_datadir}/java/jcstress-core.jar
install -Dpm 0644 build-rpm/jcstress-tests.jar %{buildroot}%{jcstress_home}/jcstress-tests.jar
install -Dpm 0644 %{SOURCE3} %{buildroot}%{jcstress_home}/jopt-simple.jar
install -d %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/jcstress <<'EOF'
#!/bin/sh
exec java --enable-native-access=ALL-UNNAMED \
    -cp '%{_datadir}/java/jcstress-core.jar:%{jcstress_home}/jcstress-tests.jar:%{jcstress_home}/jopt-simple.jar:%{jna_classpath}' \
    org.openjdk.jcstress.Main "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/jcstress

%check
runtime_cp="build-rpm/jcstress-core.jar:%{SOURCE3}:%{jna_classpath}"
test_cp="$runtime_cp:%{_datadir}/java/junit.jar:%{_datadir}/java/hamcrest.jar:%{SOURCE4}:%{SOURCE5}:%{SOURCE6}:build-rpm/core-tests"
mkdir -p build-rpm/core-tests
find jcstress-core/src/test/java -name '*.java' | LC_ALL=C sort > build-rpm/core-test.sources
javac --release 17 -encoding UTF-8 -proc:none -cp "$test_cp" \
    -d build-rpm/core-tests @build-rpm/core-test.sources
cp -pr jcstress-core/src/test/resources/. build-rpm/core-tests/
test_classes=$(sed -e 's|^jcstress-core/src/test/java/||' -e '/\/Abstract[^/]*Test\.java$/d' \
    -e 's|\.java$||' -e 's|/|.|g' build-rpm/core-test.sources)
java --enable-native-access=ALL-UNNAMED -cp "$test_cp" org.junit.runner.JUnitCore $test_classes
java --enable-native-access=ALL-UNNAMED -cp "$runtime_cp:build-rpm/jcstress-tests.jar" \
    org.openjdk.jcstress.Main -l > build-rpm/test-list.log
grep -q '^org\.openjdk\.jcstress\.tests\.' build-rpm/test-list.log

%files
%doc README.md
%license LICENSE THIRD_PARTY_README
%{_bindir}/jcstress
%{_datadir}/java/jcstress-core.jar
%{jcstress_home}/

%changelog
%autochangelog
