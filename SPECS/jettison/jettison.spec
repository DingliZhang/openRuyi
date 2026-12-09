# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jettison
Version:        1.5.4
Release:        %autorelease
Summary:        JSON StAX implementation
License:        Apache-2.0
URL:            https://github.com/jettison-json/jettison
#!RemoteAsset:  sha256:bc7643e6bdb8c3a2995a4420d150ae5b414902eafedbadfdb4cf94c5de31469c
Source0:        https://maven.aliyun.com/repository/central/org/codehaus/jettison/jettison/%{version}/jettison-%{version}-sources.jar
Source1:        jettison.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
JSON StAX implementation built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/jettison.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/jettison.jar

%install
%mvn_install

%check
jar tf target/jettison.jar | grep -Fx 'org/codehaus/jettison/json/JSONObject.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
