# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap with the Maven plugin and shared-library generation toolchain.
%bcond bootstrap 1

Name:           maven-artifact-transfer
Version:        0.13.1
Release:        %autorelease
Summary:        Apache Maven artifact transfer API
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-artifact-transfer/
VCS:            git:https://github.com/apache/maven-artifact-transfer.git
#!RemoteAsset:  sha256:e65f0a33059442f259fa4a924412ff050268d6272239be2bcc4c49aae7a48776
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/shared/%{name}/%{version}/%{name}-%{version}-source-release.zip
# PATCH-FIX-FEDORA: Maven 3 compatibility fixes from Fedora's maven-artifact-transfer package.
# Reference: https://src.fedoraproject.org/rpms/maven-artifact-transfer/tree/rawhide
Patch1:         0001-Compatibility-with-Maven-3.0.3-and-later.patch
Patch2:         0002-Remove-support-for-maven-3.0.X.patch
Patch3:         0003-Port-to-maven-3.8.1.patch
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
BuildRequires:  unzip
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:34)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.aether:aether-api)
BuildRequires:  mvn(org.eclipse.aether:aether-impl)
BuildRequires:  mvn(org.eclipse.aether:aether-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
API and components used by Maven plugins to install, deploy, and resolve
artifacts.

%prep
%autosetup -p1 -n %{name}-%{version}
find . -name '*.java' -exec sed -i 's/\r//' {} +
%pom_xpath_remove pom:project/pom:parent/pom:relativePath pom.xml
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-shade-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_dep org.sonatype.aether:
find . -name 'Maven30*.java' -delete

%build
%mvn_build -j -- -Dmaven.test.skip=true -DjavaVersion=8

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar | grep -Fx 'org/apache/maven/shared/transfer/artifact/resolve/ArtifactResolver.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
