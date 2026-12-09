# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsch
Version:        0.1.55
Release:        %autorelease
Summary:        JSch SSH2 client library
License:        BSD-3-Clause
URL:            https://github.com/mwiede/jsch
#!RemoteAsset:  sha256:e01ff2d282aa1b492bbb6187b3e363cd20a6ef51a6f23ae0ec4be179570a8480
Source0:        https://maven.aliyun.com/repository/central/com/jcraft/jsch/%{version}/jsch-%{version}-sources.jar
#!RemoteAsset:  sha256:9c3537ab0b485b391b887b95fdff761de3dd3273a6931e8a1942dde4d2093cc5
Source1:        https://raw.githubusercontent.com/mwiede/jsch/master/LICENSE.txt
Source2:        jsch.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.jcraft:jzlib)

%description
JSch SSH2 client library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve com.jcraft:jzlib)" -d target/classes @target/sources
jar --create --file target/jsch.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/jsch.jar

%install
%mvn_install

%check
jar tf target/jsch.jar | grep -Fx 'com/jcraft/jsch/JSch.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
