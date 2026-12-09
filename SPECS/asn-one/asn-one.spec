# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           asn-one
Version:        0.6.0
Release:        %autorelease
Summary:        ASN.1 parsing and encoding library
License:        Apache-2.0
URL:            https://github.com/hierynomus/asn-one
#!RemoteAsset:  sha256:4a1c44c43d335d93f22d95c096e088bc4a4a11a45fd0f0df1d2e02a245708487
Source0:        https://maven.aliyun.com/repository/central/com/hierynomus/asn-one/%{version}/asn-one-%{version}-sources.jar
Source1:        LICENSE
Source2:        asn-one.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17

%description
ASN.1 parsing and encoding library used by Apache Pekko PKI support.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -cp "$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/asn-one.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/asn-one.jar

%install
%mvn_install

%check
jar tf target/asn-one.jar | grep -Fx 'com/hierynomus/asn1/ASN1InputStream.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
