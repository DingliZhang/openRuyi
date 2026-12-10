# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           super-csv
Version:        2.2.0
Release:        %autorelease
Summary:        Super CSV reader and writer library
License:        Apache-2.0
URL:            https://super-csv.github.io/super-csv/
VCS:            git:https://github.com/super-csv/super-csv.git
#!RemoteAsset:  sha256:2a877412669984bf954d4742ed5c326e84fb4f19fddfffba58ebee2059676213
Source0:        %{maven_central_mirror}/net/sf/supercsv/super-csv/%{version}/super-csv-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Super CSV is a CSV reader and writer library used by Hive Beeline for
separated-value output formats.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > super-csv.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>net.sf.supercsv</groupId><artifactId>super-csv</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/super-csv.jar -C target/classes .
%mvn_artifact super-csv.pom target/super-csv.jar
%install
%mvn_install
%check
jar tf target/super-csv.jar | grep -Fx 'org/supercsv/io/CsvListWriter.class'
jar tf target/super-csv.jar | grep -Fx 'org/supercsv/prefs/CsvPreference.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
