# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fastdoubleparser
Version:        2.0.1
Release:        %autorelease
Summary:        Fast numeric parsing for Java
License:        MIT AND BSD-2-Clause AND BSL-1.0
URL:            https://github.com/wrandelshofer/FastDoubleParser
VCS:            git:https://github.com/wrandelshofer/FastDoubleParser.git
#!RemoteAsset:  sha256:3eed04cec2c87cde307692dd9bd4ca7ed1db33caab7bf52906835201d4d946e8
Source0:        https://codeload.github.com/wrandelshofer/FastDoubleParser/tar.gz/refs/tags/v%{version}#/FastDoubleParser-%{version}.tar.gz
# Upstream publishes a flattened POM for the assembled artifact.
#!RemoteAsset:  sha256:922b2ea73b7aa0368f1346e6b791bc8c901c42d0c90fb1d4efefcd3d532e6df8
Source1:        https://maven.aliyun.com/repository/central/ch/randelshofer/fastdoubleparser/%{version}/fastdoubleparser-%{version}.pom
# Use distribution build plugins and run the unit tests without JMH benchmarks.
Patch2000:      2000-build-parser-modules-offline.patch
# Select Arabic-Indic digits in the fixtures under newer CLDR releases.
Patch2001:      2001-set-arabic-numbering-system-for-tests.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -pl :fastdoubleparser-java8,:fastdoubleparser-java11,:fastdoubleparser-java17,:fastdoubleparser-java21,:fastdoubleparser-java23,:fastdoubleparser-dev
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
FastDoubleParser parses decimal and hexadecimal floating-point values and
arbitrary-precision decimal and integer values. Its multi-release JAR
uses specialized implementations on newer versions of Java.

%prep
%autosetup -n FastDoubleParser-%{version} -p1
sed -i 's|<javaVersion>1\.8</javaVersion>|<javaVersion>8</javaVersion>|' fastdoubleparser-java8/pom.xml
%mvn_package ':fastdoubleparser-java*' __noinstall
%mvn_package :fastdoubleparser-dev __noinstall

%build -a
# Assemble the public JAR from the private Maven modules using the layout
# defined by fastdoubleparser/src/assembly/mrjar.xml.
install -d target/runtime
cp -a fastdoubleparser-java8/target/classes/. target/runtime/
parser_package=ch/randelshofer/fastdoubleparser
for java_version in 11 17 21 23; do
    classes="fastdoubleparser-java${java_version}/target/classes"
    runtime="target/runtime/META-INF/versions/${java_version}"
    install -d "$runtime/$parser_package"
    install -pm 0644 "$classes/module-info.class" "$runtime/"
    install -pm 0644 "$classes/$parser_package"/FastDoubleSwar*.class \
        "$classes/$parser_package"/FastIntegerMath*.class "$runtime/$parser_package/"
done
install -pm 0644 "fastdoubleparser-java11/target/classes/$parser_package"/BigSignificand*.class \
    "target/runtime/META-INF/versions/11/$parser_package/"
printf '%s\n' 'Manifest-Version: 1.0' 'Multi-Release: true' \
    'Automatic-Module-Name: ch.randelshofer.fastdoubleparser' \
    'SCM-URL: https://github.com/wrandelshofer/FastDoubleParser' \
    'Git-Commit-Id: 2e1235766719b2db4f24c5c28920012850333833' \
    'Git-Commit-Time: 2024-11-10T15:51:23Z' \
    'Bundle-License: MIT; link=https://github.com/wrandelshofer/FastDoubleParser/blob/v%{version}/LICENSE' \
    > target/manifest.mf
jar --create --file target/%{name}-%{version}.jar --manifest target/manifest.mf \
    --date 2024-11-10T15:51:23Z -C target/runtime .
%mvn_artifact %{SOURCE1} target/%{name}-%{version}.jar

%check
for java_version in 11 17 21 23; do
    jar --describe-module --file target/%{name}-%{version}.jar --release "$java_version" \
        | grep -F 'ch.randelshofer.fastdoubleparser'
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE
%license fastdoubleparser-dev/src/main/resources/ch.randelshofer.fastdoubleparser/META-INF/thirdparty-LICENSE

%changelog
%autochangelog
