# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-net
Version:        3.9.0
Release:        %autorelease
Summary:        Apache Commons Net protocol library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-net/
#!RemoteAsset:  sha256:b910528017f757a8b54f4e764d3e0fadccf7a25aaf2acd666674585ae6e58b55
Source0:        https://maven.aliyun.com/repository/central/commons-net/commons-net/%{version}/commons-net-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Source2:        commons-net.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Apache Commons Net protocol library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/commons-net.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/commons-net.jar

%install
%mvn_install

%check
jar tf target/commons-net.jar | grep -Fx 'org/apache/commons/net/ftp/FTPClient.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
