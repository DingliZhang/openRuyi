# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           asn-one
Version:        0.6.0
Release:        %autorelease
Summary:        ASN.1 encoder and decoder for Java
License:        Apache-2.0
URL:            https://github.com/hierynomus/asn-one
VCS:            git:https://github.com/hierynomus/asn-one.git
#!RemoteAsset:  sha256:f3e15e349d718c9fdaf1c1f0661eadf20d3c994d3d2da0e9bd4ce0dfb590be29
Source0:        https://codeload.github.com/hierynomus/asn-one/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:c2e7f76d229f2a35e392922a23a53a0e3110e9e9877da7e71566d3baa33d07d2
Source1:        https://maven.aliyun.com/repository/central/com/hierynomus/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The asn-one library reads and writes ASN.1 data using the Basic Encoding
Rules (BER) and Distinguished Encoding Rules (DER).

%prep
%autosetup
rm gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} pom.xml
# Gradle publishes implementation dependencies in the Maven runtime scope.
# ASN1InputStream also needs the logging API at compile time.
%pom_xpath_remove "pom:dependency[pom:artifactId='slf4j-api']/pom:scope"
%pom_add_plugin :maven-jar-plugin . '
    <configuration>
      <archive>
        <manifestEntries>
          <Automatic-Module-Name>com.hierynomus.asnone</Automatic-Module-Name>
        </manifestEntries>
      </archive>
    </configuration>'

%files -f .mfiles
%doc README.adoc
%license LICENSE

%changelog
%autochangelog
