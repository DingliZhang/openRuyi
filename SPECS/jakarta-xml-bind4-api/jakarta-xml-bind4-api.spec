# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jakarta-xml-bind4-api
Version:        4.0.2
Release:        %autorelease
Summary:        Jakarta XML Binding API
License:        EDL-1.0
URL:            https://jakarta.ee/
#!RemoteAsset:  sha256:184305ed5a6591daca02bfd326fc3cd76262f67348147dcaf1b4bd61135a981a
Source0:        %{maven_central_mirror}/jakarta/xml/bind/jakarta.xml.bind-api/%{version}/jakarta.xml.bind-api-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api) = 2.1.3
%description
Jakarta XML Binding API
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.md LICENSE
cp -p META-INF/NOTICE.md NOTICE
cat > jakarta.xml.bind-api.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.xml.bind</groupId><artifactId>jakarta.xml.bind-api</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>jakarta.activation</groupId><artifactId>jakarta.activation-api</artifactId><version>2.1.3</version></dependency></dependencies></project>
POM
%build
CP=$(xmvn-resolve jakarta.activation:jakarta.activation-api:2.1.3)
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -not -path './target/*' | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -cp "$CP" -d target/classes @sources
jar --create --file target/jakarta.xml.bind-api.jar -C target/classes .
%mvn_artifact jakarta.xml.bind-api.pom target/jakarta.xml.bind-api.jar
%install
%mvn_install
%check
jar tf target/jakarta.xml.bind-api.jar | grep -Fx 'jakarta/xml/bind/JAXBContext.class'
%files -f .mfiles
%license LICENSE NOTICE
%changelog
%autochangelog
