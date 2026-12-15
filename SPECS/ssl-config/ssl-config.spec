# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}-core_2.12

Name:           ssl-config
Version:        0.7.1
Release:        %autorelease
Summary:        TLS configuration for JVM applications
License:        Apache-2.0
URL:            https://github.com/lightbend/ssl-config
VCS:            git:https://github.com/lightbend/ssl-config.git
#!RemoteAsset:  sha256:b21ac2207ec9c9a9e89c2e85daca0f87e3bb0da49039d01772aaca14284dcc99
Source0:        https://codeload.github.com/lightbend/ssl-config/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:bdba333c63a806053ba36b5d465d52eaec21501678d44f6e014ab647b2a1d10a
Source1:        https://maven.aliyun.com/repository/central/com/typesafe/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.typesafe:config)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)

%description
SSL Config reads Typesafe Config settings for JVM key stores, trust stores,
protocols and cipher suites. This package provides the Scala 2.12 library.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_set "pom:dependency[pom:artifactId='scala-library']/pom:version" 2.12
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Automatic-Module-Name>ssl.config.core</Automatic-Module-Name>
        <Export-Package>com.typesafe.sslconfig.*;version=%{version}</Export-Package>
        <Bundle-SymbolicName>com.typesafe.sslconfig</Bundle-SymbolicName>
        <Import-Package>!sun.misc,!sun.security.*,*</Import-Package>
      </instructions>
    </configuration>'
mv ssl-config-core/src .
# Upstream deprecates the development certificate generators. Their private
# sun.security.x509 calls are unavailable starting with JDK 21.
rm src/main/scala/com/typesafe/sslconfig/ssl/Fake{,Chained}KeyStore.scala

%build -p
mkdir -p target/classes
find src/main/{scala,scala-2.12} -name '*.scala' | LC_ALL=C sort > main.sources
scalac-2.12 -J-Xmx1g -target:jvm-1.8 -encoding UTF-8 -classpath "$(xmvn-resolve com.typesafe:config)" \
    -d target/classes @main.sources

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
