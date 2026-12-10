# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           tink
Version:        1.16.0
Release:        %autorelease
Summary:        Google Tink subtle cryptographic primitives used by Spark
License:        Apache-2.0
URL:            https://github.com/tink-crypto/tink-java
VCS:            git:https://github.com/tink-crypto/tink-java.git
#!RemoteAsset:  sha256:44672360227d35acb46bcf8a5e52fd6d51b4fabe4ff40858091a656839731618
Source0:        %{maven_central_mirror}/com/google/crypto/tink/tink/%{version}/tink-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.code.findbugs:jsr305) = 3.0.2
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations) = 2.36.0
%description
Google Tink cryptographic primitives. This is a deliberately reduced source
build containing the pure-Java subtle AEAD, streaming AEAD, HKDF, randomness,
X25519, Ed25519, and XChaCha20-Poly1305 classes needed by Apache Spark network encryption and Nimbus JOSE. It does not
contain Tink's protobuf keyset serialization or the full key management API.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > tink.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.google.crypto.tink</groupId><artifactId>tink</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>com.google.code.findbugs</groupId><artifactId>jsr305</artifactId><version>3.0.2</version></dependency><dependency><groupId>com.google.errorprone</groupId><artifactId>error_prone_annotations</artifactId><version>2.36.0</version></dependency></dependencies></project>
POM
cat > sources <<'TINK_SOURCES'
com/google/crypto/tink/config/internal/TinkFipsDisabled.java
com/google/crypto/tink/subtle/AesGcmJce.java
com/google/crypto/tink/subtle/AesGcmHkdfStreaming.java
com/google/crypto/tink/subtle/StreamSegmentEncrypter.java
com/google/crypto/tink/subtle/StreamSegmentDecrypter.java
com/google/crypto/tink/subtle/Hex.java
com/google/crypto/tink/subtle/Hkdf.java
com/google/crypto/tink/subtle/Random.java
com/google/crypto/tink/subtle/X25519.java
com/google/crypto/tink/subtle/Ed25519Sign.java
com/google/crypto/tink/subtle/Ed25519Verify.java
com/google/crypto/tink/subtle/XChaCha20Poly1305.java
TINK_SOURCES
%build
errorprone=$(xmvn-resolve com.google.errorprone:error_prone_annotations:2.36.0)
jsr305=$(xmvn-resolve com.google.code.findbugs:jsr305:3.0.2)
install -d target/classes
javac --release 11 -encoding UTF-8 -cp "$errorprone:$jsr305" -sourcepath . -d target/classes @sources
jar --create --file target/tink.jar -C target/classes .
%mvn_artifact tink.pom target/tink.jar
%install
%mvn_install
%check
jar tf target/tink.jar | grep -Fx 'com/google/crypto/tink/subtle/AesGcmJce.class'
jar tf target/tink.jar | grep -Fx 'com/google/crypto/tink/subtle/AesGcmHkdfStreaming.class'
jar tf target/tink.jar | grep -Fx 'com/google/crypto/tink/subtle/X25519.class'
jar tf target/tink.jar | grep -Fx 'com/google/crypto/tink/subtle/Ed25519Sign.class'
jar tf target/tink.jar | grep -Fx 'com/google/crypto/tink/subtle/XChaCha20Poly1305.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
