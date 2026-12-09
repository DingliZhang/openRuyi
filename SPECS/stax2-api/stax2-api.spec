# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           stax2-api
Version:        4.2.1
Release:        %autorelease
Summary:        Stax2 XML API extension
License:        BSD-2-Clause
URL:            https://github.com/FasterXML/stax2-api
#!RemoteAsset:  sha256:f12158ed9f34ae2e95916bdf6e4277719e354b2522c0e6720b29012273f6c6ed
Source0:        https://maven.aliyun.com/repository/central/org/codehaus/woodstox/stax2-api/%{version}/stax2-api-%{version}-sources.jar
Source2:        stax2-api.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Stax2 XML API extension built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE 2>/dev/null || cp -p META-INF/LICENSE.txt LICENSE 2>/dev/null || cp -p META-INF/LICENSE.md LICENSE 2>/dev/null || true

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/stax2-api.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/stax2-api.jar

%install
%mvn_install

%check
jar tf target/stax2-api.jar | grep -Fx 'org/codehaus/stax2/XMLInputFactory2.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
