# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opensaml
Version:        4.3.2
Release:        %autorelease
Summary:        OpenSAML Java libraries for SAML messages and profiles
License:        Apache-2.0
URL:            https://codeberg.org/Shibboleth/java-opensaml
VCS:            git:https://codeberg.org/Shibboleth/java-opensaml.git
# The mirror and Codeberg tag point to commit 9f92ff8f808795c6b3d7dafc675aa0185e9b25a4.
#!RemoteAsset:  sha256:89d6bb1e8215ab9a8526bcd16b954761cf62304e83884499a12c67fdd7374197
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
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(javax.json:javax.json-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(net.shibboleth.utilities:java-support) >= 8.4.2
BuildRequires:  mvn(net.spy:spymemcached)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.santuario:xmlsec)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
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
%pom_remove_plugin :maven-javadoc-plugin opensaml-parent
%pom_xpath_remove pom:profiles opensaml-saml-impl opensaml-storage-impl
%pom_xpath_remove -r "pom:dependency[pom:scope='test']" opensaml-parent
%pom_remove_dep :spring-test opensaml-soap-impl
%pom_xpath_inject pom:properties '
    <slf4j.groupId>org.slf4j</slf4j.groupId>
    <httpclient.groupId>org.apache.httpcomponents</httpclient.groupId>' opensaml-parent
%pom_xpath_inject "pom:dependency[not(pom:version)]" '<version>any</version>' \
    opensaml-{parent,core,messaging-*,profile-*,saml-*,security-*,soap-*,storage-*,xacml-impl,xmlsec-*}

# OpenSAML 4 targets the javax namespaces. The packaged JSON-P 1.x
# API and provider use the original pre-Jakarta coordinates.
%pom_change_dep jakarta.json:jakarta.json-api javax.json:javax.json-api opensaml-storage-impl
%pom_change_dep org.glassfish:jakarta.json :javax.json opensaml-storage-impl

# JPAStorageService only imports the API. The application chooses the
# entity manager. The optional LDAP store still needs the ldaptive driver.
%pom_change_dep org.hibernate:hibernate-core jakarta.persistence:jakarta.persistence-api opensaml-storage-impl
%pom_remove_dep :ldaptive opensaml-storage-impl
rm opensaml-storage-impl/src/main/java/org/opensaml/storage/impl/LDAPStorageService.java

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
