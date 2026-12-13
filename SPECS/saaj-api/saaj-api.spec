# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           saaj-api
Version:        1.4.2
Release:        %autorelease
Summary:        SOAP with Attachments API for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/saaj-api
VCS:            git:https://github.com/jakartaee/saaj-api.git
#!RemoteAsset:  sha256:c08d9d960f6f057387baba3f4605d2acc1cf01942f40ee723d480c42fa6f6728
Source0:        https://codeload.github.com/jakartaee/saaj-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The discovery tests install a SecurityManager in the forked JVM.
BuildOption(build):  -j -- -f api/pom.xml -Djvm=%{_jvmdir}/java-21-openjdk/bin/java

BuildRequires:  java-21-openjdk-headless
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
The javax.xml.soap API provides interfaces for creating, inspecting and
exchanging SOAP messages with attachments.

%prep
%autosetup
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_xpath_remove pom:Implementation-Build-Id api

# The provider tests load META-INF/services from the test class path.
# Give the jaxm.properties scenarios a private, writable JDK configuration.
mkdir api/test-jdk
cp -aL %{_jvmdir}/java-21-openjdk/conf api/test-jdk/
ln -s %{_jvmdir}/java-21-openjdk/lib api/test-jdk/
%pom_add_plugin :maven-surefire-plugin api '
  <configuration>
    <useModulePath>false</useModulePath>
    <argLine>-Djava.security.manager=allow -Djava.home=${project.basedir}/test-jdk -DrunUnsafe=true</argLine>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
