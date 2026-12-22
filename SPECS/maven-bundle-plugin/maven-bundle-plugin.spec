# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-bundle-plugin
Version:        6.2.0
Release:        %autorelease
Summary:        Maven plugin for building OSGi bundles
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:9ce71cb635c3f56e7840cea839e7f38cf4764abf133da7267ba7ac9260d974fa
Source0:        https://archive.apache.org/dist/felix/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.bundlerepository)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.utils)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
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
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.metatype)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)

%description
The Apache Felix Maven Bundle Plugin builds OSGi bundles, generates
manifests and baseline reports, and maintains bundle repositories.

%prep
%autosetup

%pom_xpath_replace "pom:project/pom:parent/pom:relativePath" '<relativePath/>'
%pom_remove_plugin org.apache.rat:apache-rat-plugin
# The invoker suite starts separate Maven projects with a test repository.
%pom_remove_plugin :maven-invoker-plugin
# BaselineReport uses the sink API. Maven Site supplies the renderer.
%pom_remove_dep org.apache.maven.doxia:doxia-site-renderer
%pom_change_dep org.osgi:osgi.core org.osgi:org.osgi.core:any
# The manifest generator uses the OSGi MetaTypeService API.
%pom_change_dep org.apache.felix:org.apache.felix.metatype org.osgi:org.osgi.service.metatype:any
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc changelog.txt
%license LICENSE NOTICE

%changelog
%autochangelog
