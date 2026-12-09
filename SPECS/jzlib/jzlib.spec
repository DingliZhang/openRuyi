# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jzlib
Version:        1.0.7
Release:        %autorelease
Summary:        JZlib zlib compression library
License:        BSD-3-Clause
URL:            http://www.jcraft.com/jzlib/
#!RemoteAsset:  sha256:3ffa036c377e76370609ebdcfb25c13a764e4e1a16f109c87599f121aa5b85bf
Source0:        https://maven.aliyun.com/repository/central/com/jcraft/jzlib/%{version}/jzlib-%{version}-sources.jar
#!RemoteAsset:  sha256:c1bb73988bcf95175284f9927a13d9016f0f8463005d1de2f02976be91451b0f
Source1:        http://www.jcraft.com/jzlib/LICENSE.txt
Source2:        jzlib.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
JZlib zlib compression library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/jzlib.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/jzlib.jar

%install
%mvn_install

%check
jar tf target/jzlib.jar | grep -Fx 'com/jcraft/jzlib/JZlib.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
