# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-crt-java
Version:        0.50.3
Release:        %autorelease
Summary:        Java bindings for the AWS Common Runtime
License:        Apache-2.0
URL:            https://github.com/awslabs/aws-crt-java
VCS:            git:https://github.com/awslabs/aws-crt-java.git
#!RemoteAsset:  sha256:e8f9f16ec355aa3be325d2bc799d99cf5b2ac9776579ab98dbc3d5b56b6a0a08
Source0:        https://codeload.github.com/awslabs/aws-crt-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:fe2c2ea1ae2088e8fcd350a16e3ad7ed2b360d6d2abfa846261eea122ea77666
Source1:        https://maven.aliyun.com/repository/central/software/amazon/awssdk/crt/aws-crt/%{version}/aws-crt-%{version}.pom
#!RemoteAsset:  sha256:84d1687a6a99a9efe842c742cf48d5f7273dfe1ad0d534b724235f24de5007fe
Source2:        https://codeload.github.com/awslabs/aws-c-auth/tar.gz/cf69fb7edf7c973524348bbcecda1b1684de4d5e#/aws-c-auth-cf69fb7edf7c.tar.gz
#!RemoteAsset:  sha256:2b2665b51d2de9494211282eb08c0944490b9c3450622d2d480ca27cd0e8110c
Source3:        https://codeload.github.com/awslabs/aws-c-cal/tar.gz/2441187f3bdbe0f0fe7fa5dd1736be98227ad556#/aws-c-cal-2441187f3bdb.tar.gz
#!RemoteAsset:  sha256:2c73555467e62a4afbea79b149632c00c15878ea280e02ac28a0a55b6d0087b2
Source4:        https://codeload.github.com/awslabs/aws-c-common/tar.gz/cbff09898fe5b41c976e76498b8bc8626e16f562#/aws-c-common-cbff09898fe5.tar.gz
#!RemoteAsset:  sha256:af935bbddd2256655679dfeae2e3072f5d348755a04de2c037c14f8a57c984ca
Source5:        https://codeload.github.com/awslabs/aws-c-compression/tar.gz/891312c058e69a4d55f569f79dde1ee221982532#/aws-c-compression-891312c058e6.tar.gz
#!RemoteAsset:  sha256:51b412df1404b2045ab372156cd73c7cd75e0d7e6de610adfda59f535eda0810
Source6:        https://codeload.github.com/awslabs/aws-c-event-stream/tar.gz/d32600bfecc6616cab0c478f96ea5a779f03e05e#/aws-c-event-stream-d32600bfecc6.tar.gz
#!RemoteAsset:  sha256:017dfe9afe74b6a32abe181cc710c08a0af82c61d01695417e732e0f21d873de
Source7:        https://codeload.github.com/awslabs/aws-c-http/tar.gz/677d827be6017221fe8afc736ce8d0fbf7442129#/aws-c-http-677d827be601.tar.gz
#!RemoteAsset:  sha256:9816d82cc4f4a3eac7f35b44789315d161b3f74d5d1d5a9d953f2982e45f1c9e
Source8:        https://codeload.github.com/awslabs/aws-c-io/tar.gz/250131216fd52930cee06f15d52463ca96d017cd#/aws-c-io-250131216fd5.tar.gz
#!RemoteAsset:  sha256:eb0e39a7eb266cd3e2d759c8e1bf413e1fd136fa52964f1e6ffe8d2983da2b8b
Source9:        https://codeload.github.com/awslabs/aws-c-mqtt/tar.gz/0b1f41859071c8908bae18dd1090066f4bc10e5f#/aws-c-mqtt-0b1f41859071.tar.gz
#!RemoteAsset:  sha256:c4d92493aa327cce0874e4d34ed77b2367472de6183fe762c5442368e57e97eb
Source10:       https://codeload.github.com/awslabs/aws-c-s3/tar.gz/801646a5ee4a7c10bf521180b8a3d588685b7cbe#/aws-c-s3-801646a5ee4a.tar.gz
#!RemoteAsset:  sha256:3a171746712ba9207f3e0f17bd851f783a822570bf62d3b66053b981894d81d9
Source11:       https://codeload.github.com/awslabs/aws-c-sdkutils/tar.gz/66a79c011dbe057fcc6e9620f93a52c2c29843e8#/aws-c-sdkutils-66a79c011dbe.tar.gz
#!RemoteAsset:  sha256:29153448cec758bbaff6cb0be912d2553c59eafff233868a29d6ecb85f71f954
Source12:       https://codeload.github.com/awslabs/aws-checksums/tar.gz/12cd22e81543b8547132762023076ab6afa25559#/aws-checksums-12cd22e81543.tar.gz
#!RemoteAsset:  sha256:3b0a172b6d7371fe4f09c1d693671ce92e04ef0c21a23f8178d8a3cd6b496074
Source13:       https://codeload.github.com/awslabs/s2n/tar.gz/036986196aeb7b9921943f71efccebe4219640af#/s2n-036986196aeb.tar.gz
# Bind the TLS transport to the system OpenSSL library.
Patch2000:      2000-system-libcrypto.patch

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  openssl-devel
Requires:       java-headless
Provides:       bundled(aws-c-auth) = 0.cf69fb7edf7c
Provides:       bundled(aws-c-cal) = 0.2441187f3bdb
Provides:       bundled(aws-c-common) = 0.cbff09898fe5
Provides:       bundled(aws-c-compression) = 0.891312c058e6
Provides:       bundled(aws-c-event-stream) = 0.d32600bfecc6
Provides:       bundled(aws-c-http) = 0.677d827be601
Provides:       bundled(aws-c-io) = 0.250131216fd5
Provides:       bundled(aws-c-mqtt) = 0.0b1f41859071
Provides:       bundled(aws-c-s3) = 0.801646a5ee4a
Provides:       bundled(aws-c-sdkutils) = 0.66a79c011dbe
Provides:       bundled(aws-checksums) = 0.12cd22e81543
Provides:       bundled(s2n) = 0.036986196aeb

# The CRT class loads this JNI library for the Java bindings.
%global __provides_exclude_from ^%{_libdir}/libaws-crt-jni[.]so$

%description
The AWS Common Runtime provides asynchronous networking, authentication
and transfer services for Java applications. This package ships the Java
API and the native library loaded through java.library.path.

%prep
%autosetup -N
# Unpack the exact source revisions recorded in the release submodules.
mkdir licenses
tar -xf %{SOURCE2} --strip-components=1 -C crt/aws-c-auth
tar -xf %{SOURCE3} --strip-components=1 -C crt/aws-c-cal
tar -xf %{SOURCE4} --strip-components=1 -C crt/aws-c-common
tar -xf %{SOURCE5} --strip-components=1 -C crt/aws-c-compression
tar -xf %{SOURCE6} --strip-components=1 -C crt/aws-c-event-stream
tar -xf %{SOURCE7} --strip-components=1 -C crt/aws-c-http
tar -xf %{SOURCE8} --strip-components=1 -C crt/aws-c-io
tar -xf %{SOURCE9} --strip-components=1 -C crt/aws-c-mqtt
tar -xf %{SOURCE10} --strip-components=1 -C crt/aws-c-s3
tar -xf %{SOURCE11} --strip-components=1 -C crt/aws-c-sdkutils
tar -xf %{SOURCE12} --strip-components=1 -C crt/aws-checksums
tar -xf %{SOURCE13} --strip-components=1 -C crt/s2n
%autopatch -p1
for project in crt/*; do
    for file in "$project"/LICENSE* "$project"/NOTICE*; do
        if [ -f "$file" ]; then
            cp -p "$file" "licenses/${project##*/}-${file##*/}"
        fi
    done
done

%build
export JAVA_HOME=%{java_home}
%cmake -DBUILD_SHARED_LIBS=OFF -DUSE_OPENSSL=ON -DBUILD_TESTING=OFF \
    -DAWS_WARNINGS_ARE_ERRORS=OFF -DCMAKE_POSITION_INDEPENDENT_CODE=ON
%cmake_build
mkdir classes
find src/main/java -name '*.java' | sort > sources
javac --release 8 -cp "$(build-classpath graal-sdk/nativeimage)" -d classes @sources
cp -a src/main/resources/. classes/
jar --create --file aws-crt.jar -C classes .
%mvn_artifact %{SOURCE1} aws-crt.jar

%install
install -Dpm 0755 "$(find %{_vpath_builddir} -name libaws-crt-jni.so -print -quit)" \
    %{buildroot}%{_libdir}/libaws-crt-jni.so
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses
%{_libdir}/libaws-crt-jni.so

%changelog
%autochangelog
