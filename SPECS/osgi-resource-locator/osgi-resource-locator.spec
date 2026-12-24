# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-resource-locator
Version:        3.0.0
Release:        %autorelease
Summary:        Service and resource discovery across OSGi bundles
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/eclipse-ee4j/glassfish-hk2-extra
VCS:            git:https://github.com/eclipse-ee4j/glassfish-hk2-extra.git
#!RemoteAsset:  sha256:f061878d9ce7b92fcb613a6422007e639a88ba03d0918e10781ce87fe837eaf7
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-hk2-extra/tar.gz/refs/tags/%{version}-RELEASE#/glassfish-hk2-extra-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  osgi-resource-locator/pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.11.4)
BuildRequires:  mvn(org.osgi:org.osgi.framework)

%description
The HK2 resource locator discovers service providers and other resources
across bundle class loaders in an OSGi framework.

%prep
%autosetup -n glassfish-hk2-extra-%{version}-RELEASE
# The release version is already valid for OSGi. The HK2 plugin itself builds with this locator.
%pom_remove_plugin :osgiversion-maven-plugin osgi-resource-locator
sed -i 's/project\.osgi\.version/project.version/' osgi-resource-locator/osgi.bundle
%pom_remove_plugin :maven-javadoc-plugin osgi-resource-locator
# The locator and its activator only import the OSGi Framework API.
%pom_remove_dep org.osgi:osgi.cmpn osgi-resource-locator
%pom_change_dep org.osgi:osgi.core org.osgi:org.osgi.framework:any:provided osgi-resource-locator
chmod a-x LICENSE.md README.md
sed -i 's/\r$//' LICENSE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
