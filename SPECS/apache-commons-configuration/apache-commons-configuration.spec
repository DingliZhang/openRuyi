# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global current_version 2.15.1
%global legacy_version 1.10

Name:           apache-commons-configuration
Version:        %{current_version}
Release:        %autorelease
Summary:        Configuration management for Java applications
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-configuration/
VCS:            git:https://github.com/apache/commons-configuration.git
#!RemoteAsset:  sha256:17ddbb7a0358487200e36a7d1c2fd58a5c1355510d0baf7ec4677ce45b21f1c1
Source0:        https://codeload.github.com/apache/commons-configuration/tar.gz/refs/tags/rel/commons-configuration-%{current_version}#/commons-configuration-rel-commons-configuration-%{current_version}.tar.gz
#!RemoteAsset:  sha256:01168ad9e16e2c168dfe1e20a8af1dd312707edf9631de68eb8a909fd5e3fb7b
Source1:        https://codeload.github.com/apache/commons-configuration/tar.gz/refs/tags/CONFIGURATION_1_10#/commons-configuration-%{legacy_version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-digester:commons-digester)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-jxpath:commons-jxpath)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-jexl3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.commons:commons-vfs2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.yaml:snakeyaml)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
Apache Commons Configuration reads settings from properties, XML, JSON,
YAML and servlet environments. It supports hierarchical configuration,
interpolation, reloading and XPath queries.

%package -n %{name}1
Version:        %{legacy_version}
Summary:        Configuration management for the original Commons Configuration API

%description -n %{name}1
Apache Commons Configuration 1 reads Java properties, XML and property
lists through the org.apache.commons.configuration interfaces. These
interfaces are used by Atlas and the Hive replication client.

%prep
%autosetup -c -a 1
mv commons-configuration-rel-commons-configuration-%{current_version} config2
mv commons-configuration-CONFIGURATION_1_10 config1

pushd config2
%pom_remove_plugin :maven-checkstyle-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_remove_dep :log4j-1.2-api
%pom_remove_dep :log4j-core
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any

# Use the same expression engine as Hive. Only the private lookup
# implementation refers to JEXL types.
%pom_change_dep :commons-jexl org.apache.commons:commons-jexl3:any
sed -i 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' pom.xml
sed -i -e 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' \
    -e 's/\.jexl3.Expression;/.jexl3.JexlExpression;/' \
    -e 's/final Expression exp/final JexlExpression exp/' \
    -e 's/new JexlEngine()/new org.apache.commons.jexl3.JexlBuilder().create()/' \
    src/main/java/org/apache/commons/configuration2/interpol/ExprLookup.java

# Spring and Commons VFS are optional adapters. httpcore-nio is a
# workaround for Moditect and is not referenced by the library.
%pom_remove_dep org.springframework:spring-core
%pom_remove_dep org.springframework:spring-beans
%pom_remove_dep :commons-vfs2
%pom_remove_dep :httpcore-nio
rm -r src/main/java/org/apache/commons/configuration2/spring
rm src/main/java/org/apache/commons/configuration2/io/VFSFileSystem.java \
   src/main/java/org/apache/commons/configuration2/reloading/VFSFileHandlerReloadingDetector.java

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# Use the automatic module name from the Commons parent.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'
popd

pushd config1
%pom_xpath_set pom:properties/pom:maven.compiler.source 8
%pom_xpath_set pom:properties/pom:maven.compiler.target 8
%pom_xpath_inject pom:project/pom:properties '<commons.module.name>org.apache.commons.configuration</commons.module.name>'
%pom_change_dep javax.servlet:servlet-api javax.servlet:javax.servlet-api:any:provided
%pom_remove_dep :xml-apis
%pom_remove_dep log4j:log4j
%pom_remove_plugin :maven-source-plugin

# ConfigurationConverter exposes ExtendedProperties in its public API.
%pom_xpath_remove "pom:dependency[pom:artifactId='commons-collections']/pom:optional"

# Only the private expression evaluator uses the old JEXL API.
%pom_change_dep :commons-jexl org.apache.commons:commons-jexl3:any
sed -i 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' pom.xml
sed -i -e 's/org.apache.commons.jexl2/org.apache.commons.jexl3/g' \
    -e 's/\.jexl3.Expression;/.jexl3.JexlExpression;/' \
    -e 's/Expression exp =/JexlExpression exp =/' \
    -e 's/new JexlEngine()/new org.apache.commons.jexl3.JexlBuilder().create()/' \
    src/main/java/org/apache/commons/configuration/interpol/ExprLookup.java

# Skip inherited Javadoc resources and source and test classifiers.
%pom_add_plugin :maven-antrun-plugin . '
  <executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-source-plugin . '
  <executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-jar-plugin . '
  <executions><execution><id>default</id><phase>none</phase></execution></executions>'

# Exclude site publication metadata and upstream release reports.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# Use the automatic module name from the Commons parent.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'
popd

%build
for dir in config2 config1; do
    pushd "$dir"
    %mvn_build -j -f -- -Pmodule-name,!jacoco -Dmaven.compiler.release=8 -DbuildNumber.skip=true
    popd
done

%install
pushd config2
%mvn_install
popd

pushd config1
xmvn-install -R .xmvn-reactor -n %{name}1 -d "%{buildroot}"
popd

%files -f config2/.mfiles
%doc config2/README.md
%license config2/LICENSE.txt config2/NOTICE.txt

%files -n %{name}1 -f config1/.mfiles
%doc config1/RELEASE-NOTES.txt
%license config1/LICENSE.txt config1/NOTICE.txt

%changelog
%autochangelog
