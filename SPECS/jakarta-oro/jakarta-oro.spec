# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-oro
Version:        2.0.8
Release:        %autorelease
Summary:        Perl, AWK and glob pattern matching for Java
License:        Apache-1.1
URL:            https://jakarta.apache.org/oro/
VCS:            svn:https://svn.apache.org/repos/asf/jakarta/oro/trunk/
#!RemoteAsset:  sha256:4c4f3c7c479994c3ce09f542d4fbdc03eed58a2d7f320d32f2baf238b5b6f566
Source0:        https://archive.apache.org/dist/jakarta/oro/source/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:9aa9dfeb2e85e1d5e7932c87140697cecc2b0fadd933d679fd420a2e43831a82
Source1:        https://maven.aliyun.com/repository/central/oro/oro/%{version}/oro-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Jakarta ORO provides Java regular expression engines and utilities for
pattern matching, substitutions, splitting and file name filtering.

%prep
%autosetup
# The Apache source distribution also contains a prebuilt copy.
rm %{name}-%{version}.jar
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/java src/test/java
mv src/java/org src/main/java/
# Upstream builds the examples and command line tools outside the library.
mv src/java/{examples,tools} src/test/java/

%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Bundle-SymbolicName>org.apache.oro</Bundle-SymbolicName>
        <Export-Package>org.apache.oro.*</Export-Package>
      </instructions>
    </configuration>'

%mvn_file :oro %{name} oro

%files -f .mfiles
%doc CHANGES CONTRIBUTORS ISSUES README
%license LICENSE

%changelog
%autochangelog
