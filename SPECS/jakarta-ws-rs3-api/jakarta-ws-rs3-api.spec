# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jakarta-ws-rs3-api
Version:        3.1.0
Release:        %autorelease
Summary:        Jakarta RESTful Web Services API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://jakarta.ee/
#!RemoteAsset:  sha256:9daf5a26dd3dce53049784a7d5258037f7b3da7df07eaa19a02efb785719052e
Source0:        %{maven_central_mirror}/jakarta/ws/rs/jakarta.ws.rs-api/%{version}/jakarta.ws.rs-api-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 4.0.2
%description
Jakarta RESTful Web Services API
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.md LICENSE
cp -p META-INF/NOTICE.md NOTICE
cat > jakarta.ws.rs-api.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.ws.rs</groupId><artifactId>jakarta.ws.rs-api</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>jakarta.xml.bind</groupId><artifactId>jakarta.xml.bind-api</artifactId><version>4.0.2</version></dependency></dependencies></project>
POM
%build
CP=$(xmvn-resolve jakarta.xml.bind:jakarta.xml.bind-api:4.0.2)
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -not -path './target/*' | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -cp "$CP" -d target/classes @sources
jar --create --file target/jakarta.ws.rs-api.jar -C target/classes .
%mvn_artifact jakarta.ws.rs-api.pom target/jakarta.ws.rs-api.jar
%install
%mvn_install
%check
jar tf target/jakarta.ws.rs-api.jar | grep -Fx 'jakarta/ws/rs/core/Response.class'
%files -f .mfiles
%license LICENSE NOTICE
%changelog
%autochangelog
