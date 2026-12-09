# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           commons-crypto
Version:        1.1.0
Release:        %autorelease
Summary:        Apache Commons cryptographic stream and cipher library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-crypto/
VCS:            git:https://github.com/apache/commons-crypto.git
#!RemoteAsset:  sha256:dec10430a4c4a426296a0430e318355d7b06050b115a1c83b34adebd76c84f53
Source0:        %{maven_central_mirror}/org/apache/commons/commons-crypto/%{version}/commons-crypto-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Apache Commons Crypto provides cryptographic ciphers and encrypted streams.
This reduced package builds the Java implementation and retains the JDK JCE
fallback, but omits the optional JNA and native OpenSSL integrations.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
rm -rf org/apache/commons/crypto/jna
cp -p %{SOURCE1} LICENSE
cat > commons-crypto.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.commons</groupId><artifactId>commons-crypto</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/commons-crypto.jar -C target/classes .
%mvn_artifact commons-crypto.pom target/commons-crypto.jar
%install
%mvn_install
%check
jar tf target/commons-crypto.jar | grep -Fx 'org/apache/commons/crypto/cipher/CryptoCipherFactory.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
