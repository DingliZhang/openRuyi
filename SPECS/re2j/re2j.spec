# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           re2j
Version:        1.2
Release:        %autorelease
Summary:        Google RE2/J regular expression library
License:        BSD-3-Clause
URL:            https://github.com/google/re2j
#!RemoteAsset:  sha256:43a81e5a7bf2b3119b592910098cca0835f012d2805bcfdade44cdc8f2bdfb48
Source0:        https://maven.aliyun.com/repository/central/com/google/re2j/re2j/%{version}/re2j-%{version}-sources.jar
#!RemoteAsset:  sha256:26a6133577cc8e48d7c002ac4d4a554786e7c0e1732e10f2db205e5e494c411b
Source1:        https://raw.githubusercontent.com/google/re2j/main/LICENSE
Source2:        re2j.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Google RE2/J regular expression library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/re2j.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/re2j.jar

%install
%mvn_install

%check
jar tf target/re2j.jar | grep -Fx 'com/google/re2j/Pattern.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
