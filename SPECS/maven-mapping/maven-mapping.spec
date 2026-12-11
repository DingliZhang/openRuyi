# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-mapping
Version:        3.0.0
Release:        %autorelease
Summary:        Maven artifact file-name mapping library
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-mapping/
#!RemoteAsset:  sha256:853af6b2e388dedc064ef5091c890812d4cf894e37d088b1c0666a6f62467fd5
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  unzip

%description
Apache Maven Mapping interpolates artifact file names from Maven project
and dependency properties.

%prep
%autosetup
# The release parent wires in its publication plugins.
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.maven.shared</groupId>'
%pom_change_dep :maven-plugin-testing-harness org.apache.maven.plugin-testing:maven-plugin-testing-harness:3.3.0:test
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE
install -Dpm 0644 DEPENDENCIES src/main/resources/META-INF/DEPENDENCIES

%check
jar tf target/%{name}-%{version}.jar > target/jar-contents
grep -Fx org/apache/maven/shared/mapping/MappingUtils.class target/jar-contents
test -s target/surefire-reports/TEST-org.apache.maven.shared.mapping.MappingUtilsTest.xml

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
