# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jakarta-activation-api
Version:        2.1.3
Release:        %autorelease
Summary:        Jakarta Activation API
License:        EDL-1.0
URL:            https://jakarta.ee/
#!RemoteAsset:  sha256:954abd2c15376fe6a78cf1cad259988e51d689e74ea0eeb5c01894786bc92662
Source0:        %{maven_central_mirror}/jakarta/activation/jakarta.activation-api/%{version}/jakarta.activation-api-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Jakarta Activation API
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.md LICENSE
cp -p META-INF/NOTICE.md NOTICE
cat > jakarta.activation-api.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.activation</groupId><artifactId>jakarta.activation-api</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies></dependencies></project>
POM
%build
CP=
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -not -path './target/*' | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
jar --create --file target/jakarta.activation-api.jar -C target/classes .
%mvn_artifact jakarta.activation-api.pom target/jakarta.activation-api.jar
%install
%mvn_install
%check
jar tf target/jakarta.activation-api.jar | grep -Fx 'jakarta/activation/DataHandler.class'
%files -f .mfiles
%license LICENSE NOTICE
%changelog
%autochangelog
