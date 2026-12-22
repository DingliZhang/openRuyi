# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tink
Version:        1.24.0
Release:        %autorelease
Summary:        Java implementation of the Tink cryptographic APIs
License:        Apache-2.0
URL:            https://developers.google.com/tink
VCS:            git:https://github.com/tink-crypto/tink-java.git
#!RemoteAsset:  sha256:7b62078bae90d4ef71201a572ba0e69e64b68752da5f5555ae4c971f71677b42
Source0:        https://codeload.github.com/tink-crypto/tink-java/tar.gz/refs/tags/v%{version}#/tink-java-v%{version}.tar.gz
#!RemoteAsset:  sha256:0b2bf071a1f09a8132d29396e22b6bb69a5064885cfcd14ab615d6a8bbd4eae0
Source1:        https://maven.aliyun.com/repository/central/com/google/crypto/tink/tink/%{version}/tink-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.http-client:google-http-client)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  protobuf-devel

%description
Tink provides Java abstractions for authenticated encryption, signatures,
key management and other cryptographic operations.

%prep
%autosetup -n tink-java-%{version}
cp -p %{SOURCE1} pom.xml
%pom_xpath_remove pom:project/pom:repositories
# Keep the automatic module name declared by the upstream BUILD.bazel.
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive>
      <manifestEntries>
        <Automatic-Module-Name>com.google.crypto.tink</Automatic-Module-Name>
      </manifestEntries>
    </archive>
  </configuration>'
%pom_change_dep org.conscrypt:conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk:any
# The JVM artifact omits the Android integration. Bazel keeps test-only
# classes alongside their corresponding production libraries.
base=com/google/crypto/tink
sed "s/TINK_VERSION_LABEL/%{version}/g" src/main/java/$base/Version.java.templ > src/main/java/$base/Version.java
rm -r src/main/java/$base/integration/android
# config/internal/BUILD.bazel selects TinkFipsDisabled.java by default.
rm src/main/java/$base/config/internal/TinkFipsEnabled.java
pushd src/main/java/$base
rm testing/*.java internal/testing/*.java */internal/testing/*.java \
    keyderivation/internal/test/*.java KmsClientsTestUtil.java \
    internal/{KeyTester,SlowInputStream}.java \
    aead/internal/LegacyAesCtrHmacTestKeyManager.java \
    mac/internal/{AesCmacTestUtil,HmacTestUtil,LegacyHmacTestKeyManager}.java \
    prf/internal/{AesCmacPrfTestUtil,AesCmacPrfWycheproofTestUtil,LegacyHmacPrfTestKeyManager,LegacyHmacPrfTestUtil}.java \
    streamingaead/internal/LegacyAesGcmHkdfStreamingTestKeyManager.java
popd

%build -p
protoc -I. --java_out=src/main/java proto/*.proto

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
