# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           woodstox-core
Version:        5.4.0
Release:        %autorelease
Summary:        Woodstox XML processor
License:        Apache-2.0
URL:            https://github.com/FasterXML/woodstox
#!RemoteAsset:  sha256:2313aab46ac74e6ad575c889da35af0249efafd32d3dbf84509129b7459831ee
Source0:        https://maven.aliyun.com/repository/central/com/fasterxml/woodstox/woodstox-core/%{version}/woodstox-core-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Source2:        woodstox-core.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)

%description
Woodstox XML processor built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -rf com/ctc/wstx/msv com/ctc/wstx/osgi

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve org.codehaus.woodstox:stax2-api)" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/woodstox-core.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/woodstox-core.jar

%install
%mvn_install

%check
jar tf target/woodstox-core.jar | grep -Fx 'com/ctc/wstx/stax/WstxInputFactory.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
