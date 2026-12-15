# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opensaml
Version:        3.4.6
Release:        %autorelease
Summary:        OpenSAML Java libraries for SAML messages and profiles
License:        Apache-2.0
URL:            https://codeberg.org/Shibboleth/java-opensaml
VCS:            git:https://codeberg.org/Shibboleth/java-opensaml.git
# The mirror and Codeberg tag point to commit ab46c63f9c3d90ec80a93d3c6242d14551ecf15e.
#!RemoteAsset:  sha256:fbe905b001f142ab83f94520e9111dc9cd1e80b9f970241f6d62704ba3856b27
Source0:        https://codeload.github.com/unofficial-shibboleth-mirror/java-opensaml/tar.gz/refs/tags/%{version}#/java-opensaml-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt#/opensaml-LICENSE.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  opensaml-parent/pom.xml
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(javax.json:javax.json-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.shibboleth.utilities:java-support)
BuildRequires:  mvn(net.spy:spymemcached)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.santuario:xmlsec)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.cryptacular:cryptacular)
BuildRequires:  mvn(org.glassfish:javax.json)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
OpenSAML provides Java implementations of the SAML, SOAP and XACML
protocols, including XML signatures, encryption, metadata handling and
replay protection. Storage services include memory, servlet, client,
Memcached and JPA implementations. The LDAP store is omitted.

%prep
%autosetup -n java-opensaml-%{version}
cp -p %{SOURCE1} LICENSE.txt

# Keep the upstream parent, modules, service descriptors and production BOM.
%pom_remove_parent opensaml-parent
%pom_disable_module ../opensaml-tests-bom opensaml-parent
%pom_xpath_remove pom:repositories opensaml-parent
%pom_remove_plugin :maven-site-plugin opensaml-parent
%pom_xpath_remove -r "pom:dependency[pom:scope='test']" opensaml-parent
%pom_remove_dep :spring-test opensaml-soap-impl
%pom_xpath_remove pom:dependencyManagement opensaml-parent
%pom_xpath_inject pom:properties '<httpclient.groupId>org.apache.httpcomponents</httpclient.groupId>' opensaml-parent
%pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>' \
    opensaml-{parent,core,messaging-*,profile-*,saml-*,security-*,soap-*,storage-*,xmlsec-impl}
%pom_add_dep org.slf4j:slf4j-api opensaml-parent

%pom_change_dep :bcprov-jdk15on :bcprov-jdk18on opensaml-security-api
%pom_change_dep org.apache.velocity:velocity :velocity-engine-core opensaml-saml-impl

# JPAStorageService only uses the persistence API. The application supplies
# the entity manager. Keep the other stores independent of the LDAP driver.
%pom_change_dep :hibernate-jpa-2.1-api jakarta.persistence:jakarta.persistence-api opensaml-storage-impl
%pom_remove_dep :hibernate-entitymanager opensaml-storage-impl
%pom_remove_dep :spring-orm opensaml-storage-impl
%pom_remove_dep :ldaptive opensaml-storage-impl
rm opensaml-storage-impl/src/main/java/org/opensaml/storage/impl/LDAPStorageService.java

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
