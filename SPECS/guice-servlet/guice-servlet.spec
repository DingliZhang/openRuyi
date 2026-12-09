# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           guice-servlet
Version:        5.1.0
Release:        %autorelease
Summary:        Google Guice servlet extension
License:        Apache-2.0
URL:            https://github.com/google/guice
#!RemoteAsset:  sha256:f335cea56a8f0c75ffe052167a70b2c619c55d8f01a7f17e6d75e485832826e5
Source0:        https://maven.aliyun.com/repository/central/com/google/inject/extensions/guice-servlet/%{version}/guice-servlet-%{version}-sources.jar
Source1:        guice-servlet.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 4.0.4

%description
Google Guice servlet extension built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve com.google.inject:guice):$(xmvn-resolve com.google.guava:guava):$(xmvn-resolve javax.inject:javax.inject):$(xmvn-resolve jakarta.servlet:jakarta.servlet-api)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/guice-servlet.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/guice-servlet.jar

%install
%mvn_install

%check
jar tf target/guice-servlet.jar | grep -Fx 'com/google/inject/servlet/GuiceFilter.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
