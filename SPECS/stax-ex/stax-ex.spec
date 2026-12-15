# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 2.1.0

Name:           stax-ex
Version:        1.8.3
Release:        %autorelease
Summary:        Streaming XML extensions for binary data
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-stax-ex
VCS:            git:https://github.com/eclipse-ee4j/jaxb-stax-ex.git
#!RemoteAsset:  sha256:f0e34d8421419c5f33ff0be3086e89c3a05eac7bcf2983b0f45092b64d48890c
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-stax-ex/tar.gz/refs/tags/%{version}#/jaxb-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:e4241780478c837ead3adaa931f5d5cc4d4e22615e8439b3f9d37c8eff31f3c0
Source1:        https://codeload.github.com/eclipse-ee4j/jaxb-stax-ex/tar.gz/refs/tags/%{jakarta_version}#/jaxb-%{name}-%{jakarta_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
# Activation is provided by the container in the old POM, but the Java
# module descriptor requires it transitively on the module path.
Requires:       mvn(jakarta.activation:jakarta.activation-api)

%description
StAX-Ex extends the streaming API for XML with support for binary data
and optimized handling of attachments.

%global javax_version %{version}

%package -n jakarta-stax-ex
Version:        %{jakarta_version}
Summary:        Streaming XML extensions for Jakarta Activation

%description -n jakarta-stax-ex
This variant exposes jakarta.activation and jakarta.xml.bind types for
binary attachments in XML streams.

%prep
%autosetup -c -a 1
mv jaxb-%{name}-%{javax_version} javax
mv jaxb-%{name}-%{jakarta_version} jakarta
cat > pom.xml <<'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.jvnet.staxex</groupId>
  <artifactId>stax-ex-build</artifactId>
  <version>%{javax_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>javax</module>
    <module>jakarta</module>
  </modules>
</project>
EOF
for module in javax jakarta; do
    %pom_remove_plugin :maven-enforcer-plugin $module
    %pom_remove_plugin :buildnumber-maven-plugin $module
    %pom_remove_plugin :glassfish-copyright-maven-plugin $module
    %pom_remove_plugin :maven-source-plugin $module
    %pom_remove_plugin :spotbugs-maven-plugin $module
    %pom_xpath_remove pom:Implementation-Build-Id $module
done
%pom_xpath_set pom:activation.version 2 jakarta
%pom_xpath_set pom:xml.bind-api.version 4 jakarta
%mvn_package :stax-ex-build __noinstall
%mvn_compat_version org.jvnet.staxex:stax-ex:*::%{jakarta_version} 2 %{jakarta_version}
%mvn_package org.jvnet.staxex:stax-ex:*::%{jakarta_version} jakarta

%files -f .mfiles
%doc javax/README.md
%license javax/LICENSE.md javax/NOTICE.md

%files -n jakarta-stax-ex -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%changelog
%autochangelog
