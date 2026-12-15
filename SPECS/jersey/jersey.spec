# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 3.0.18

Name:           jersey
Version:        2.47
Release:        %autorelease
Summary:        JAX-RS reference implementation and servlet integration
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://eclipse-ee4j.github.io/jersey/
VCS:            git:https://github.com/eclipse-ee4j/jersey.git
#!RemoteAsset:  sha256:1ab25c541cc3ef3761f33941744167e41f813e0cc9fe733d758fc83af9477d70
Source0:        https://codeload.github.com/eclipse-ee4j/jersey/tar.gz/refs/tags/%{version}#/jersey-%{version}.tar.gz
#!RemoteAsset:  sha256:63114e4b398df19310e3c3479c63f955bb5a37893a1fa43a87ebb1f22488d224
Source1:        https://codeload.github.com/eclipse-ee4j/jersey/tar.gz/refs/tags/%{jakarta_version}#/jersey-%{jakarta_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(com.sun.istack:istack-commons-maven-plugin)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api:3)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)
BuildRequires:  mvn(org.glassfish.hk2:hk2-locator)
BuildRequires:  mvn(org.glassfish.hk2:hk2-locator:3)
BuildRequires:  mvn(org.glassfish.hk2:osgi-resource-locator)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(xerces:xercesImpl)

%description
Jersey implements the JAX-RS client and server APIs. Its servlet
containers, HK2 injection support, JAXB and Jettison providers integrate REST
resources with Java applications.

%package wadl-doclet
Summary:        WADL resource documentation generator for Jersey

%description wadl-doclet
Javadoc doclet that extracts resource documentation for WADL.

%global javax_version %{version}

%package -n jersey3
Version:        %{jakarta_version}
Summary:        Jersey client and server for Jakarta REST

%description -n jersey3
Jersey 3 implements the jakarta.ws.rs client and server APIs and
integrates with Jakarta Servlet 5 and HK2 3.

%prep
%autosetup -n jersey-%{javax_version} -a 1
mv jersey-%{jakarta_version} jakarta
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='bom' or .='core-common' or .='core-server' or .='core-client' or .='containers' or .='inject' or .='media' or .='ext')]"
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='jaxb' and .!='json-jettison']" media
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='wadl-doclet']" ext
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='bom' or .='core-common' or .='core-server' or .='core-client' or .='containers' or .='inject')]" jakarta
%pom_xpath_inject pom:project/pom:modules '<module>jakarta</module>'

for tree in . jakarta; do
    pushd "$tree"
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
    %pom_remove_plugin :glassfish-copyright-maven-plugin bom
    %pom_remove_plugin :buildnumber-maven-plugin core-common
    %pom_remove_plugin :maven-jaxb-plugin core-server
    # Package the legal resources from the corresponding source tree.
    %pom_xpath_inject pom:project/pom:properties '
      <legal.source.folder>${maven.multiModuleProjectDirectory}/'"$tree"'</legal.source.folder>
      <buildNumber>${maven.build.timestamp}</buildNumber>'
    popd
done

# Jersey 2 uses the javax interfaces, including in the servlet containers.
%pom_change_dep org.glassfish.hk2.external:jakarta.inject javax.inject:javax.inject:any core-common core-client core-server containers/jersey-servlet-core media/jaxb
%pom_change_dep jakarta.servlet:jakarta.servlet-api javax.servlet:javax.servlet-api:any:provided containers/jersey-servlet containers/jersey-servlet-core

# Select the Jakarta API line only for the Jersey 3 modules.
%pom_xpath_set pom:properties/pom:jaxrs.api.impl.version 3 jakarta
%pom_xpath_set pom:properties/pom:jakarta.annotation.version 3 jakarta
# Match the annotation packages exported by the Jakarta 3 bundle.
%pom_xpath_set pom:properties/pom:jakarta.annotation.osgi.version 'jakarta.annotation.*;version="[3.0,4)"' jakarta
%pom_xpath_set pom:properties/pom:jakarta.persistence.version 3 jakarta
%pom_xpath_set pom:properties/pom:jakarta.validation.api.version 3 jakarta
%pom_xpath_set pom:properties/pom:jakarta.jaxb.api.version 4 jakarta
%pom_xpath_set pom:properties/pom:hk2.version 3 jakarta
%pom_change_dep com.sun.activation:jakarta.activation jakarta.activation:jakarta.activation-api:2:provided jakarta/core-common
%mvn_compat_version 'org.glassfish.jersey*:*:*::%{jakarta_version}' 3 %{jakarta_version}
%mvn_package 'org.glassfish.jersey*:*:*::%{jakarta_version}' jakarta

# Each family uses "project" as its parent artifact ID.
for family in containers ext inject media; do
    %mvn_file "org.glassfish.jersey.$family:project" "%{name}/$family-project"
done
%mvn_package :jersey-wadl-doclet wadl-doclet

sed -i 's/\r$//' README.md jakarta/README.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%files wadl-doclet -f .mfiles-wadl-doclet
%license LICENSE.md NOTICE.md

%files -n jersey3 -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%changelog
%autochangelog
