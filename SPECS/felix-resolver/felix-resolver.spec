# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.apache.felix.resolver

Name:           felix-resolver
Version:        2.0.0
Release:        %autorelease
Summary:        Apache Felix implementation of the OSGi resolver
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:1c7aa21e17442f8c03c0c5bf48b725fb5eaaa16404d4832aa25589148d95119c
Source0:        https://archive.apache.org/dist/felix/%{artifact}-%{version}-source-release.zip
Source1:        %{name}.mf
# Use the resolver test suite's resource and capability fixtures.
Patch0:         2000-use-existing-package-source-test-fixtures.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.utils)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  unzip

%description
Apache Felix Resolver calculates the wiring between OSGi bundle
capabilities and requirements.

%prep
%autosetup -n %{artifact}-%{version} -p1
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.felix</groupId>'
%pom_xpath_replace pom:project/pom:packaging '<packaging>jar</packaging>'
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin org.apache.rat:apache-rat-plugin
%pom_change_dep org.osgi:org.osgi.core org.osgi:org.osgi.core:6.0.0
%pom_remove_dep org.mockito:mockito-all

cp -p %{SOURCE1} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

install -d src/main/resources/OSGI-OPT/src src/main/resources/META-INF
cp -pr src/main/java/org src/main/resources/OSGI-OPT/src/
cp -pr src/main/resources/org src/main/resources/OSGI-OPT/src/
cp -p LICENSE src/main/resources/META-INF/LICENSE
cp -p src/main/appended-resources/META-INF/DEPENDENCIES src/main/resources/META-INF/
cat NOTICE src/main/appended-resources/META-INF/NOTICE > src/main/resources/META-INF/NOTICE

%check
jar tf target/%{artifact}-%{version}.jar > target/jar-contents
grep -Fx org/apache/felix/resolver/ResolverImpl.class target/jar-contents
grep -Fx org/osgi/service/resolver/Resolver.class target/jar-contents
test -s target/surefire-reports/TEST-org.apache.felix.resolver.test.FELIX_4914_Test.xml
test -s target/surefire-reports/TEST-org.apache.felix.resolver.test.ResolverTest.xml

%files -f .mfiles
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
