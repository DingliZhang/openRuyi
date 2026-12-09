# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xml-resolver
Version:        1.2
Release:        %autorelease
Summary:        XML entity and URI resolver library
License:        Apache-2.0
URL:            https://xmlresolver.org/
#!RemoteAsset:  sha256:53915f3c5181ec712d18fde7f13a90c53d94a1b2f69f20b604424dbb2be5b227
Source0:        https://maven.aliyun.com/repository/central/xml-resolver/xml-resolver/%{version}/xml-resolver-%{version}-sources.jar
Source1:        xml-resolver.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
XML entity and URI resolver library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
if test -f META-INF/LICENSE.txt; then cp -p META-INF/LICENSE.txt LICENSE; elif test -f META-INF/LICENSE; then cp -p META-INF/LICENSE LICENSE; else cp -p org/apache/xml/resolver/LICENSE.resolver.txt LICENSE; fi
rm -rf org/apache/xml/resolver/tests


%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/xml-resolver.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/xml-resolver.jar

%install
%mvn_install

%check
jar tf target/xml-resolver.jar | grep -Fx 'org/apache/xml/resolver/Catalog.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
