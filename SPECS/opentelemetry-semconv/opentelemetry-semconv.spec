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
#!RemoteAsset:  sha256:3fe4e727e06dec160d5b7662ba8ea51edb0092371b4634b7f2f86cd54175670d
Source2:        https://maven.aliyun.com/repository/central/io/opentelemetry/semconv/opentelemetry-semconv-incubating/%{version}-alpha/opentelemetry-semconv-incubating-%{version}-alpha.pom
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
# The Cloud Metrics exporter uses both the stable and incubating attributes.
cp -p %{SOURCE1} semconv/pom.xml
cp -p %{SOURCE2} semconv-incubating/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.opentelemetry.semconv</groupId>
  <artifactId>semconv-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>semconv</module>
    <module>semconv-incubating</module>
  </modules>
</project>
EOF
%mvn_package :semconv-reactor __noinstall
# The Gradle publication does not declare the compile-only API.
%pom_add_dep io.opentelemetry:opentelemetry-api semconv semconv-incubating
for part in semconv semconv-incubating; do
    %pom_add_plugin :maven-jar-plugin "$part" "
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>io.opentelemetry.${part/-/.}</Automatic-Module-Name>
            <Implementation-Title>opentelemetry-$part</Implementation-Title>
            <Implementation-Version>\${project.version}</Implementation-Version>
          </manifestEntries>
        </archive>
      </configuration>"
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
