# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 8.3
%global build_number 1
%global jtharness_tag jt6.0-b24
%global junit_version 1.14.2
%global testng_version 7.3.0
%global guice_version 5.1.0
%global jcommander_version 1.82
%global jtreg_home %{_datadir}/jtreg

# Use the same Maven Central mirror as the Maven package.
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jtreg
Version:        %{upstream_version}+%{build_number}
Release:        %autorelease
Summary:        Regression test harness for OpenJDK
License:        GPL-2.0-only AND (GPL-2.0-only WITH Classpath-exception-2.0) AND Apache-2.0 AND BSD-3-Clause AND EPL-1.0 AND EPL-2.0
URL:            https://openjdk.org/projects/code-tools/jtreg/
VCS:            git:https://github.com/openjdk/jtreg.git
#!RemoteAsset:  sha256:f54c1772da0123c3a494ece93063fa7067b8a9f5d124db0aff7d13c846362828
Source0:        https://github.com/openjdk/jtreg/archive/refs/tags/jtreg-%{version}.tar.gz
#!RemoteAsset:  sha256:ad934a81fdf2b5e01d3e5c78c11b03d291b6ae81001c8901eb5adeeee5415532
Source1:        https://github.com/openjdk/jtharness/archive/refs/tags/%{jtharness_tag}.zip
#!RemoteAsset:  sha256:5566ffe2aa48263867bca745925f73bf7b01591b30d9a60f191c0b16fa0955e9
Source2:        %{maven_central_mirror}/org/junit/platform/junit-platform-console-standalone/%{junit_version}/junit-platform-console-standalone-%{junit_version}.jar
#!RemoteAsset:  sha256:63727488f9717d57f0d0a0fee5a1fc10a2be9cfcff2ec3a7187656d663c0774e
Source3:        %{maven_central_mirror}/org/testng/testng/%{testng_version}/testng-%{testng_version}.jar
#!RemoteAsset:  sha256:4130e50bfac48099c860f0d903b91860c81a249c90f38245f8fed58fc817bc26
Source4:        %{maven_central_mirror}/com/google/inject/guice/%{guice_version}/guice-%{guice_version}.jar
#!RemoteAsset:  sha256:deeac157c8de6822878d85d0c7bc8467a19cc8484d37788f7804f039dde280b1
Source5:        %{maven_central_mirror}/com/beust/jcommander/%{jcommander_version}/jcommander-%{jcommander_version}.jar
#!RemoteAsset:  sha256:c1b9df1275e769f3dbab000d1e457a2d4b0f28eb5da6c77e48dc37eeba202ed7
Source6:        https://raw.githubusercontent.com/cbeust/testng/%{testng_version}/LICENSE.txt
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  asmtools >= 9.1~b01
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  unzip
BuildRequires:  zip

# Private test framework libraries from the upstream distribution.
Provides:       bundled(guice) = %{guice_version}
Provides:       bundled(jcommander) = %{jcommander_version}
Provides:       bundled(jtharness) = 6.0~b24
Provides:       bundled(junit-platform-console-standalone) = %{junit_version}
Provides:       bundled(testng) = %{testng_version}

Requires:       asmtools >= 9.1~b01
Requires:       coreutils
Requires:       grep
Requires:       java-devel
Requires:       sed

%description
jtreg runs regression tests for OpenJDK and supports Java, shell,
JUnit, TestNG, and assembler-based tests. The package also includes
jtdiff for comparing results. Use --with-jtreg=%{jtreg_home} when
configuring an OpenJDK build.

%prep
%autosetup -n %{name}-%{name}-%{upstream_version}-%{build_number} -a 1
mkdir -p notices/junit notices/guice
unzip -j %{SOURCE2} 'LICENSE*.txt' 'META-INF/LICENSE*' -d notices/junit
unzip -j %{SOURCE4} META-INF/LICENSE META-INF/NOTICE -d notices/guice

%global jtreg_make_args %{shrink: \
    ASMTOOLS_JAR=%{_datadir}/java/asmtools.jar \
    BUILDDIR="$PWD/build-rpm" \
    BUILD_VERSION=%{upstream_version} \
    BUILD_MILESTONE= \
    BUILD_NUMBER=b%{build_number} \
    BUILD_VERSION_STRING=%{version} \
    JAVATEST_JAR="$PWD/jtharness-build/binaries/lib/javatest.jar" \
    JDKHOME="$jdk_home" \
    JTHARNESS_NOTICES="$PWD/jtharness-%{jtharness_tag}/LICENSE $PWD/jtharness-%{jtharness_tag}/legal/copyright.txt $PWD/jtharness-%{jtharness_tag}/THIRD-PARTY" \
    JUNIT_JARS=%{SOURCE2} \
    JUNIT_NOTICES="$(printf '%%s ' "$PWD"/notices/junit/*)" \
    TESTNG_JARS="%{SOURCE3} %{SOURCE4} %{SOURCE5}" \
    TESTNG_NOTICES="%{SOURCE6} $PWD/notices/guice/LICENSE $PWD/notices/guice/NOTICE"}

%build
jdk_home="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
export JAVA_HOME="$jdk_home"
ant --noconfig -nouserlib -f jtharness-%{jtharness_tag}/build/build.xml \
    -DBUILD_DIR="$PWD/jtharness-build"
image="$PWD/build-rpm/images/jtreg"
mkdir -p "$image/doc/jtreg"
# Ship the FAQ from source since the HTML rendering requires Pandoc.
%make_build -C make %{jtreg_make_args} \
    JTREG_DOCS="$image/doc/jtreg/tag-spec.html $image/doc/jtreg/usage.txt"

%install
image=build-rpm/images/jtreg
install -d %{buildroot}%{jtreg_home}/bin %{buildroot}%{_bindir}
cp -a "$image/lib" "$image/doc" "$image/legal" %{buildroot}%{jtreg_home}/
rm %{buildroot}%{jtreg_home}/lib/asmtools.jar
ln -s ../../java/asmtools.jar %{buildroot}%{jtreg_home}/lib/asmtools.jar

for tool in jtreg jtdiff; do
    install -pm0755 "$image/bin/$tool" %{buildroot}%{jtreg_home}/bin/
    printf '#!/bin/sh\nexec "%%s" "$@"\n' "%{jtreg_home}/bin/$tool" > %{buildroot}%{_bindir}/"$tool"
    chmod 0755 %{buildroot}%{_bindir}/"$tool"
done

%check
jdk_home="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
build-rpm/images/jtreg/bin/jtreg -jdk:"$jdk_home" -version | grep -F 'jtreg %{version}'
make -C make %{jtreg_make_args} \
    "$PWD/build-rpm/test/jasmreporting.ok" \
    "$PWD/build-rpm/test/JUnitLibsTest.ok" \
    "$PWD/build-rpm/test/TestNGJUnitTest.agentvm.ok" \
    "$PWD/build-rpm/test/TestNGJUnitTest.othervm.ok"

%files
%license LICENSE COPYRIGHT
%license %{jtreg_home}/legal
%doc README.md CHANGELOG.md src/share/doc/javatest/regtest/faq.md
%doc %{jtreg_home}/doc
%dir %{jtreg_home}
%{jtreg_home}/bin/
%{jtreg_home}/lib/
%{_bindir}/jtreg
%{_bindir}/jtdiff

%changelog
%autochangelog
