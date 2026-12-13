# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-cdi
Version:        4.1.0
Release:        %autorelease
Summary:        Jakarta Contexts and Dependency Injection APIs
License:        Apache-2.0
URL:            https://jakarta.ee/specifications/cdi/
VCS:            git:https://github.com/jakartaee/cdi.git
#!RemoteAsset:  sha256:f20edea3dcaa39c97b21fb268ab1d9b061807b036b4e64d91e7a39b5c757c78e
Source0:        https://codeload.github.com/jakartaee/cdi/tar.gz/refs/tags/%{version}#/cdi-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -DskipSBOM

BuildRequires:  java-21-openjdk-headless
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.testng:testng)

%description
Jakarta CDI defines contexts, dependency injection and events for Java
applications. This package includes its language model and Expression
Language integration.

%prep
%autosetup -n cdi-%{version}
%pom_disable_module spec
%pom_disable_module ide-config
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :impsort-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin

# The upstream privileged tests install a Security Manager. Run only that
# execution on JDK 21, keeping the regular tests on the default JDK.
%pom_xpath_inject "pom:execution[pom:id='privileged-test']/pom:configuration" \
    '<jvm>%{_jvmdir}/java-21-openjdk/bin/java</jvm>' api

# XMvn loads the Surefire and TestNG artifacts from the system Java
# repository. Leave the upstream grants for test-classes unchanged.
sed -i 's|${settings.localRepository}|%{_javadir}|g' api/src/test/resources/java.policy

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.md

%changelog
%autochangelog
