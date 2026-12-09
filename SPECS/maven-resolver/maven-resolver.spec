# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-resolver
Version:        1.9.22
Release:        %autorelease
Summary:        Maven artifact repository and resolution APIs
License:        Apache-2.0
URL:            https://maven.apache.org/resolver/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:19f482e7f253b7d8113b7d108fb0761bcdf4e66daccfb065b1b1038375df04a9
Source0:        %{fedora_source}/maven-resolver.tar.zst/sha512/d0d6032226c013cc0d9f45ef2eb1eceb23462c5d38d4fd8741d9d987614399d006fe589798bdd7f8ab666e1fedec3f11f682b27800f18985a342b87fa0774adb/maven-resolver.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
%endif

%description
Maven artifact repository and resolution APIs.

%prep
%autosetup -n downstream/maven-resolver -p1

cp -p %{SOURCE1} .
# Cluster locks and demos require services outside the build environment.
%pom_disable_module maven-resolver-demos
%pom_disable_module maven-resolver-named-locks-hazelcast
%pom_disable_module maven-resolver-named-locks-redisson
%pom_disable_module maven-resolver-transport-classpath

# Keep the resolver tests independent of network services.
%pom_remove_dep org.eclipse.jetty: maven-resolver-transport-http
rm maven-resolver-supplier/src/test/java/org/eclipse/aether/supplier/RepositorySystemSupplierTest.java
rm maven-resolver-transport-http/src/test/java/org/eclipse/aether/transport/http/{HttpServer,HttpTransporterTest}.java

# Keep the stub repositories out of the build directory during test cleanup.
sed -i 's@new LocalRepository(new File(""))@new LocalRepository(new File(System.getProperty("java.io.tmpdir"), "resolver-test-" + java.util.UUID.randomUUID()))@' \
    maven-resolver-impl/src/test/java/org/eclipse/aether/internal/impl/DefaultArtifactResolverTest.java

%pom_remove_plugin -r :bnd-maven-plugin
%pom_xpath_remove -rf pom:manifestFile
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :japicmp-maven-plugin
%mvn_package :maven-resolver-test-util __noinstall
%mvn_alias 'org.apache.maven.resolver:maven-resolver{*}' 'org.eclipse.aether:aether@1'
%mvn_alias :maven-resolver-transport-wagon org.eclipse.aether:aether-connector-wagon

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
