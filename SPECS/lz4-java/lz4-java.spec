# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lz4-java
Version:        1.10.4
Release:        %autorelease
Summary:        LZ4 compression library for Java
License:        Apache-2.0
URL:            https://github.com/yawkat/lz4-java
#!RemoteAsset:  sha256:7ac02564cf0344b03c3c7575076234de1218dfdbdc716a550be583af10b01cb0
Source0:        https://maven.aliyun.com/repository/central/at/yawk/lz4/lz4-java/%{version}/lz4-java-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Source2:        lz4-java.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
LZ4 compression library for Java built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE


%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac -source 8 -target 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/lz4-java.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/lz4-java.jar

%install
%mvn_install

%check
jar tf target/lz4-java.jar | grep -Fx 'net/jpountz/lz4/LZ4Factory.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
