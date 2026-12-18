# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-crt-java
Version:        0.38.9
Release:        %autorelease
Summary:        Java bindings for the AWS Common Runtime
License:        Apache-2.0
URL:            https://github.com/awslabs/aws-crt-java
VCS:            git:https://github.com/awslabs/aws-crt-java.git
#!RemoteAsset:  sha256:209f86b18746715754aba245b3179acabb5cb7cb6c76d837d3320a5136afade6
Source0:        https://codeload.github.com/awslabs/aws-crt-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:38d0faa0fa1dc0165f6011a304d0976b26ce8c57f12cb335a0fbdfc56616d9d9
Source1:        https://maven.aliyun.com/repository/central/software/amazon/awssdk/crt/aws-crt/%{version}/aws-crt-%{version}.pom
#!RemoteAsset:  sha256:d6971e9790fa4efe24e3a99f4e51c19a84e0778ed6c32c64fb6cd848edd57c5b
Source2:        https://codeload.github.com/awslabs/aws-c-auth/tar.gz/cd9d6afcd42035d49bb2d0d3bef24b9faed57773#/aws-c-auth-cd9d6afcd420.tar.gz
#!RemoteAsset:  sha256:42e89b8b4605c1ca61551da2a2e421aef2c8f1a405838413e54eab43d0951130
Source3:        https://codeload.github.com/awslabs/aws-c-cal/tar.gz/8703b3e5930c9fd508025b268ab837fc9df3c4fd#/aws-c-cal-8703b3e5930c.tar.gz
#!RemoteAsset:  sha256:57a80cadbb3fc59a5e5e28f19d72f13451992db74ddc35a8beb2017c36546ba2
Source4:        https://codeload.github.com/awslabs/aws-c-common/tar.gz/2b67a658e461520f1de20d64342b91ddcedc7ebb#/aws-c-common-2b67a658e461.tar.gz
#!RemoteAsset:  sha256:4ff702f774599817061eec17a8a92a00d9356e03189eede65b1f44fd3c1a1b2b
Source5:        https://codeload.github.com/awslabs/aws-c-compression/tar.gz/f951ab2b819fc6993b6e5e6cfef64b1a1554bfc8#/aws-c-compression-f951ab2b819f.tar.gz
#!RemoteAsset:  sha256:166e3fc5ce1b859581697b245484c06a2660682115f787e4ae01ac24a3016b3c
Source6:        https://codeload.github.com/awslabs/aws-c-event-stream/tar.gz/2a0f7c9fe656c4789fa762a4ff04d06401abd282#/aws-c-event-stream-2a0f7c9fe656.tar.gz
#!RemoteAsset:  sha256:67bbc5d094f0edd815f3a51b51abde9c430a1df78acc6f7b5c369bc73572d98c
Source7:        https://codeload.github.com/awslabs/aws-c-http/tar.gz/ce0d65623bff28f03204756d9d1b3366bd0b387d#/aws-c-http-ce0d65623bff.tar.gz
#!RemoteAsset:  sha256:812d3610f639438cd4697b2bc7f85dce51a5d370f4418bc68f4fa4b4520bf309
Source8:        https://codeload.github.com/awslabs/aws-c-io/tar.gz/9c7f98dcb083bd705eeb323e77868b1e2c9d4e73#/aws-c-io-9c7f98dcb083.tar.gz
#!RemoteAsset:  sha256:28c390fc365ad366ece5668b8907c966ac99c97b454a0c35cc491d7613c82cd2
Source9:        https://codeload.github.com/awslabs/aws-c-mqtt/tar.gz/1d512d92709f60b74e2cafa018e69a2e647f28e9#/aws-c-mqtt-1d512d92709f.tar.gz
#!RemoteAsset:  sha256:60ee8f75b13742d9601f5e33144cabb79d8591174c88cdb0c622e3aafc117278
Source10:       https://codeload.github.com/awslabs/aws-c-s3/tar.gz/3afa5d08be95e82199a153e3abbe59bbb42638d7#/aws-c-s3-3afa5d08be95.tar.gz
#!RemoteAsset:  sha256:5f4b9911353a979f49e0b5846a377db29df2ed2db72d9c9e85b8201c91cd3538
Source11:       https://codeload.github.com/awslabs/aws-c-sdkutils/tar.gz/f678bda9e21f7217e4bbf35e0d1ea59540687933#/aws-c-sdkutils-f678bda9e21f.tar.gz
#!RemoteAsset:  sha256:4dd52decebfe2a5472d4d362feb732623fee22f74f6e0c5852fffb67432ed765
Source12:       https://codeload.github.com/awslabs/aws-checksums/tar.gz/9978ba2c33a7a259c1a6bd0f62abe26827d03b85#/aws-checksums-9978ba2c33a7.tar.gz
#!RemoteAsset:  sha256:b8f88c9ef688e7de1d15344278245969732e1b22030dc6064b4bbe5b65b0e98b
Source13:       https://codeload.github.com/awslabs/s2n/tar.gz/418313c274d9cb72984dcd6e5e917740bc180664#/s2n-418313c274d9.tar.gz
# Bind the TLS transport to the system OpenSSL library.
Patch2000:      2000-system-libcrypto.patch
# Use the public certificate accessors introduced in OpenSSL 1.1.
Patch2001:      2001-openssl4-asn1.patch

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  openssl-devel
Requires:       java-headless
Provides:       bundled(aws-c-auth) = 0.cd9d6afcd420
Provides:       bundled(aws-c-cal) = 0.8703b3e5930c
Provides:       bundled(aws-c-common) = 0.2b67a658e461
Provides:       bundled(aws-c-compression) = 0.f951ab2b819f
Provides:       bundled(aws-c-event-stream) = 0.2a0f7c9fe656
Provides:       bundled(aws-c-http) = 0.ce0d65623bff
Provides:       bundled(aws-c-io) = 0.9c7f98dcb083
Provides:       bundled(aws-c-mqtt) = 0.1d512d92709f
Provides:       bundled(aws-c-s3) = 0.3afa5d08be95
Provides:       bundled(aws-c-sdkutils) = 0.f678bda9e21f
Provides:       bundled(aws-checksums) = 0.9978ba2c33a7
Provides:       bundled(s2n) = 0.418313c274d9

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
