# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           jspecify
Version:        1.0.1
Release:        %autorelease
Summary:        Standard Java nullness annotations
License:        Apache-2.0
URL:            https://jspecify.dev/
VCS:            git:https://github.com/jspecify/jspecify.git
#!RemoteAsset:  sha256:664956dec926660890ea03a7b154102e7775e791a17f50c7bfb8abbbb1089f99
Source0:        https://codeload.github.com/jspecify/jspecify/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
# Use the released Maven metadata for the source project's Gradle Java module.
#!RemoteAsset:  sha256:55b38bf1a7b1d8ea518cf2f4f3ae9aaa236e61bbf0b6bd31ffb49753a059dd5e
Source1:        https://maven.aliyun.com/repository/central/org/jspecify/jspecify/%{version}/jspecify-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

# Guava needs this package before the system Maven build is available.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
JSpecify provides annotations for describing the nullness of Java types.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
# NullMarked includes the Java 9 MODULE target in its Java 8 class file.
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:3.12.1 . '
<configuration><source>8</source><target>8</target></configuration>
<executions>
  <execution>
    <id>compile-module-descriptor</id>
    <phase>compile</phase>
    <goals><goal>compile</goal></goals>
    <configuration>
      <release>9</release>
      <compileSourceRoots>
        <compileSourceRoot>${project.basedir}/src/java9/java</compileSourceRoot>
      </compileSourceRoots>
      <multiReleaseOutput>true</multiReleaseOutput>
    </configuration>
  </execution>
</executions>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin:3.3.0 . '
<configuration>
  <archive>
    <manifestEntries>
      <Multi-Release>true</Multi-Release>
      <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
      <Bundle-SymbolicName>org.jspecify.jspecify</Bundle-SymbolicName>
      <Bundle-Name>JSpecify annotations</Bundle-Name>
      <Bundle-Version>%{version}</Bundle-Version>
      <Bundle-Vendor>The JSpecify Authors</Bundle-Vendor>
      <Bundle-DocURL>https://jspecify.dev/docs/start-here</Bundle-DocURL>
      <Bundle-License>https://www.apache.org/licenses/LICENSE-2.0</Bundle-License>
      <Export-Package>org.jspecify.annotations;version="%{version}"</Export-Package>
    </manifestEntries>
  </archive>
</configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
