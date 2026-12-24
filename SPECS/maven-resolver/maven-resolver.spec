# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           maven-resolver
Version:        2.0.27
Release:        %autorelease
Summary:        Maven artifact repository and resolution APIs
License:        Apache-2.0
URL:            https://maven.apache.org/resolver/
VCS:            git:https://github.com/apache/maven-resolver.git
#!RemoteAsset:  sha256:98b433000e022a73394ef104178b90c8cb91487fdd0fae85e71e99420c409705
Source0:        https://archive.apache.org/dist/maven/resolver/maven-resolver-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j:2)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
%endif

%description
Maven artifact repository and resolution APIs.

%prep
%autosetup -n maven-resolver-%{version}

# Maven 3 uses the Apache HTTP, file and Wagon transports. Keep its
# local locking implementations. Build the Maven 3 supplier with Maven core.
for module in demos generator-gnupg generator-sigstore named-locks-hazelcast \
              named-locks-redisson supplier-mvn3 supplier-mvn4 test-http test-util tools \
              transport-jdk-parent transport-jetty transport-minio; do
    %pom_disable_module maven-resolver-$module
done
%pom_remove_dep :jetty-bom
# The bootstrap toolchain selects SLF4J 2 by its exact version.
%if %{with bootstrap}
%pom_xpath_set pom:properties/pom:version.slf4j 2.0.17
%else
%pom_xpath_set pom:properties/pom:version.slf4j 2
%endif
%pom_xpath_remove -rf "pom:dependency[pom:scope='test']"
%pom_remove_plugin -r :bnd-maven-plugin
%pom_xpath_remove -rf pom:manifestFile
%pom_remove_plugin -r :japicmp-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%mvn_alias 'org.apache.maven.resolver:maven-resolver{*}' 'org.eclipse.aether:aether@1'
%mvn_alias :maven-resolver-transport-wagon org.eclipse.aether:aether-connector-wagon

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
