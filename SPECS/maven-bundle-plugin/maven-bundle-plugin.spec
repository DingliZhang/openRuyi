# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the plugin with the Maven plugins it needs to build itself.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-bundle-plugin
Version:        5.1.9
Release:        %autorelease
Summary:        Maven plugin for building OSGi bundles
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:a2e637f773859ff638ea8c3280c2b133606d8bcbc104e803248368c8c71ff9e6
Source0:        %{fedora_source}/maven-bundle-plugin.tar.zst/sha512/6f43991b3f3036fce9711a00a095434d62e569d541a880fd8946ddc6592c9ecb2ba9a136c0232b86fc817a142824c0cc914fff9dd95088865cf6b46955f15809/maven-bundle-plugin.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.bundlerepository)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.utils)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-site-renderer)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.jdom:jdom)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%endif

%description
The Apache Felix Maven Bundle Plugin generates OSGi bundle manifests
and builds bundles from Maven projects.

%prep
%autosetup -n downstream/%{name}
# Resolve the Felix parent from the Maven repository.
%pom_xpath_replace "pom:project/pom:parent/pom:relativePath" "<relativePath/>"

%pom_remove_plugin :maven-invoker-plugin
# OBR repository and site-report goals are peripheral to bundle creation and
# require dependencies outside the available Maven closure.
rm -rf src/main/java/org/apache/felix/obrplugin
rm src/main/java/org/apache/felix/bundleplugin/baseline/BaselineReport.java
%pom_remove_dep :org.apache.felix.bundlerepository
%pom_remove_dep :maven-reporting-api
%pom_remove_dep :doxia-sink-api
%pom_remove_dep :doxia-site-renderer

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/maven-bundle-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
