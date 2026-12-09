# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-configuration2
Version:        2.10.1
Release:        %autorelease
Summary:        Apache Commons Configuration library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-configuration/
#!RemoteAsset:  sha256:63f4896e96a1e799022ee6122787940da458e514d02776c72feb53fd965f0d13
Source0:        https://maven.aliyun.com/repository/central/org/apache/commons/commons-configuration2/%{version}/commons-configuration2-%{version}-sources.jar
Source1:        commons-configuration2.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-jexl)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
Apache Commons Configuration library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
if test -f META-INF/LICENSE.txt; then cp -p META-INF/LICENSE.txt LICENSE; elif test -f META-INF/LICENSE; then cp -p META-INF/LICENSE LICENSE; else cp -p META-INF/LICENSE.txt LICENSE; fi
rm -rf org/apache/commons/configuration2/web org/apache/commons/configuration2/spring org/apache/commons/configuration2/tree/xpath
rm -f org/apache/commons/configuration2/io/VFSFileSystem.java org/apache/commons/configuration2/reloading/VFSFileHandlerReloadingDetector.java
rm -f org/apache/commons/configuration2/JSONConfiguration.java org/apache/commons/configuration2/YAMLConfiguration.java


%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve commons-beanutils:commons-beanutils):$(xmvn-resolve commons-codec:commons-codec):$(xmvn-resolve commons-logging:commons-logging):$(xmvn-resolve org.apache.commons:commons-jexl):$(xmvn-resolve org.apache.commons:commons-lang3):$(xmvn-resolve org.apache.commons:commons-text):$(xmvn-resolve xml-resolver:xml-resolver)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/commons-configuration2.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/commons-configuration2.jar

%install
%mvn_install

%check
jar tf target/commons-configuration2.jar | grep -Fx 'org/apache/commons/configuration2/PropertiesConfiguration.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
