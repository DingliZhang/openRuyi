# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-wagon
Version:        3.5.3
Release:        %autorelease
Summary:        File and HTTP transports for Maven
License:        Apache-2.0
URL:            https://maven.apache.org/wagon
VCS:            git:https://github.com/apache/maven-wagon.git
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:6ec5df38944e4de82991bef9f0b8f8a4b111d1199ace916b2fa0bc85d142e5c2
Source0:        %{fedora_source}/maven-wagon.tar.zst/sha512/3f201242de1444426a647ae5955400e064744bc0de8b17505827eee0701c453cbe00fe402cb1c58bb292a236f8695b41e44803f961dc6aa85b2e25466c7177e6/maven-wagon.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
File and HTTP transports for Maven.

%prep
%autosetup -n downstream/maven-wagon -p1

cp -p %{SOURCE1} .
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_dep :wagon-tck-http wagon-providers/wagon-http
%pom_remove_dep org.eclipse.jetty.aggregate: wagon-providers/wagon-http
# The HTTP provider tests require the Jetty test harness omitted above.
rm -r wagon-providers/wagon-http/src/test/java

# Build the file and HTTP providers with the system HTTP components.
%pom_disable_module wagon-tcks
%pom_disable_module wagon-provider-test
%pom_disable_module wagon-ssh-common-test wagon-providers
%pom_remove_dep :wagon-provider-test
%pom_remove_dep :wagon-provider-test wagon-providers
# Provider tests subclass the test harness omitted above.
find wagon-providers -type f -path '*/src/test/java/*.java' \
    -exec grep -Eq 'import org\.apache\.maven\.wagon\.(WagonTestCase|StreamingWagonTestCase|providers\.http\.tck)' {} \; -delete
%pom_disable_module wagon-ftp wagon-providers
%pom_disable_module wagon-http-lightweight wagon-providers
%pom_disable_module wagon-scm wagon-providers
%pom_disable_module wagon-ssh wagon-providers
%pom_disable_module wagon-ssh-common wagon-providers
%pom_disable_module wagon-ssh-external wagon-providers
%pom_disable_module wagon-webdav-jackrabbit wagon-providers
%pom_remove_plugin :maven-shade-plugin wagon-providers/wagon-http
%mvn_alias :wagon-http :::shaded:

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
