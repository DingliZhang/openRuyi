# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jersey
Version:        4.0.3
Release:        %autorelease
Summary:        Jersey client and server for Jakarta REST
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://eclipse-ee4j.github.io/jersey/
VCS:            git:https://github.com/eclipse-ee4j/jersey.git
#!RemoteAsset:  sha256:835f2ccd92764c68cff6e54a9ef8846b2587594b5e454f4b920549a95c237256
Source0:        https://codeload.github.com/eclipse-ee4j/jersey/tar.gz/refs/tags/%{version}#/jersey-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM
# JDK 21 and later also activate a separate Helidon transport.
BuildOption(build):  -P=-helidon-container

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.eclipse.angus:angus-activation)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(com.sun.istack:istack-commons-maven-plugin)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api:4)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.hk2:hk2-locator:4)
BuildRequires:  mvn(org.glassfish.hk2:osgi-resource-locator)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.osgi:org.osgi.core)

%description
Jersey 4 implements the jakarta.ws.rs client and server APIs and
integrates with Jakarta Servlet 6 and HK2 4.

%prep
%autosetup -n jersey-%{version}
%pom_xpath_set pom:properties/pom:revision %{version}
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='bom' or .='core-common' or .='core-server' or .='core-client' or .='containers' or .='inject')]"
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='jersey-servlet' or .='jersey-servlet-core')]" containers
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='hk2']" inject
%pom_xpath_remove "pom:profiles/pom:profile[pom:modules]"
%pom_remove_dep :junit-bom
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='findbugs']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jersey-doc-modulelist-maven-plugin
%pom_remove_plugin :directory-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin core-common
%pom_remove_plugin :maven-jaxb-plugin core-server
# Package the legal resources from the corresponding source tree.
%pom_xpath_inject pom:project/pom:properties '
  <legal.source.folder>${maven.multiModuleProjectDirectory}</legal.source.folder>
  <buildNumber>${maven.build.timestamp}</buildNumber>'

%pom_xpath_set pom:properties/pom:jaxrs.api.impl.version 4
%pom_xpath_set pom:properties/pom:jakarta.annotation.version 3
# Match the annotation packages exported by the Jakarta 3 bundle.
%pom_xpath_set pom:properties/pom:jakarta.annotation.osgi.version 'jakarta.annotation.*;version="[3.0,4)"'
%pom_xpath_set pom:properties/pom:jakarta.activation-api.version 2
%pom_xpath_set pom:properties/pom:jakarta.persistence.version 3
%pom_xpath_set pom:properties/pom:jakarta.validation.api.version 3
%pom_xpath_set pom:properties/pom:jakarta.jaxb.api.version 4
%pom_xpath_set pom:properties/pom:hk2.version 4
%mvn_compat_version 'org.glassfish.jersey*:*' 4 %{version}

# Each family uses "project" as its parent artifact ID.
for family in containers inject; do
    %mvn_file "org.glassfish.jersey.$family:project" "%{name}/$family-project"
done

sed -i 's/\r$//' README.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
