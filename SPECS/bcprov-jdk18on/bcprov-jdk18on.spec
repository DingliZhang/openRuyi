# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           bcprov-jdk18on
Version:        1.82
Release:        %autorelease
Summary:        Bouncy Castle cryptographic provider
License:        MIT
URL:            https://www.bouncycastle.org/
#!RemoteAsset:  sha256:c6b82619be3e5477a60d7b6cb70ad0f2d0081c969483e0ce9c737f15437fb51b
Source0:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcprov-jdk18on/%{version}/bcprov-jdk18on-%{version}-sources.jar
Source1:        LICENSE
Source2:        bcprov-jdk18on.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Bouncy Castle cryptographic provider built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE


%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/bcprov-jdk18on.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/bcprov-jdk18on.jar

%install
%mvn_install

%check
jar tf target/bcprov-jdk18on.jar | grep -Fx 'org/bouncycastle/jce/provider/BouncyCastleProvider.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
