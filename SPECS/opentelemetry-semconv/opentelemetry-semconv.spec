# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentelemetry-semconv
Version:        1.45.0
Release:        %autorelease
Summary:        OpenTelemetry semantic conventions for Java
License:        Apache-2.0
URL:            https://github.com/open-telemetry/semantic-conventions-java
VCS:            git:https://github.com/open-telemetry/semantic-conventions-java.git
#!RemoteAsset:  sha256:a4ba60243745a4dec5c1196d57a23f4db1bfe99eb0250b071a15765317c73680
Source0:        https://codeload.github.com/open-telemetry/semantic-conventions-java/tar.gz/refs/tags/v%{version}#/semantic-conventions-java-v%{version}.tar.gz
#!RemoteAsset:  sha256:8188d76eed5f495f5e6139e4b5b03172424dfde564795e1b7d6222648298213a
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/semconv/opentelemetry-semconv/%{version}/opentelemetry-semconv-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
OpenTelemetry semantic conventions define attribute names, values and
types shared by Java instrumentation libraries and applications.

%prep
%autosetup -n semantic-conventions-java-%{version}
rm -rf gradle/wrapper
cp -p %{SOURCE1} pom.xml
# The release tag contains the generated attributes and schema URLs.
mkdir src
mv semconv/src/main src/
# The published POM omits the API that defines the public AttributeKey type.
%pom_add_dep io.opentelemetry:opentelemetry-api
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive>
      <manifestEntries>
        <Automatic-Module-Name>io.opentelemetry.semconv</Automatic-Module-Name>
        <Implementation-Title>${project.artifactId}</Implementation-Title>
        <Implementation-Version>${project.version}</Implementation-Version>
      </manifestEntries>
    </archive>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
