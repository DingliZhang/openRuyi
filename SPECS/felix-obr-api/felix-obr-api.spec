# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           felix-obr-api
Version:        1.0.2
Release:        %autorelease
Summary:        OSGi Bundle Repository service API
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:6967fc434cf55b64be1c9a7aeed5c1bb2f321d181bac3f3e777a982cc7347026
Source0:        https://codeload.github.com/apache/felix-dev/tar.gz/refs/tags/org.osgi.service.obr-%{version}#/org.osgi.service.obr-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:7)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  unzip

%description
The OSGi Bundle Repository service API defines interfaces for describing
bundle capabilities, querying repositories, and resolving requirements.

%prep
%autosetup -n felix-dev-org.osgi.service.obr-%{version}
%pom_xpath_set pom:project/pom:parent/pom:artifactId felix-parent
%pom_xpath_set pom:project/pom:parent/pom:version 7
%pom_xpath_set pom:project/pom:parent/pom:relativePath ''
%pom_xpath_set pom:project/pom:packaging jar
%pom_remove_plugin :maven-bundle-plugin
%pom_change_dep org.apache.felix:org.osgi.core org.osgi:org.osgi.core:6.0.0

# Keep the OSGi package export while bootstrapping the Bundle Plugin.
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestEntries><Bundle-ManifestVersion>2</Bundle-ManifestVersion><Bundle-SymbolicName>org.osgi.service.obr</Bundle-SymbolicName><Bundle-Version>%{version}</Bundle-Version><Export-Package>org.osgi.service.obr;version="1.0.2";uses:="org.osgi.framework"</Export-Package><Import-Package>org.osgi.framework;version="[1.5,2)"</Import-Package></manifestEntries></archive></configuration>'

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
jar tf target/org.osgi.service.obr-%{version}.jar > jar-contents
grep -Fx org/osgi/service/obr/RepositoryAdmin.class jar-contents
grep -Fx org/osgi/service/obr/Resolver.class jar-contents
unzip -p target/org.osgi.service.obr-%{version}.jar META-INF/MANIFEST.MF | \
    grep -F 'Bundle-SymbolicName: org.osgi.service.obr'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
