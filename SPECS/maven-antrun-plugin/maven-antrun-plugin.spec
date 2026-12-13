# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-antrun-plugin
Version:        3.1.0
Release:        %autorelease
Summary:        Maven plugin for running Apache Ant tasks
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-antrun-plugin/
VCS:            git:https://github.com/apache/maven-antrun-plugin.git
#!RemoteAsset:  sha256:76773effbb33efdc28d91219e473b2142dac2da40686dd123d7d4d785dc81942
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
BuildArch:      noarch

# Use the distribution Plugin Tools together with bootstrap Modello and XMLUnit.
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:34)
BuildRequires:  unzip

%description
The Apache Maven AntRun Plugin runs Ant targets inside a Maven build.

%prep
%autosetup
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%pom_add_plugin org.apache.maven.plugins:maven-plugin-plugin . \
    '<configuration><helpPackageName>org.apache.maven.plugins.antrun</helpPackageName></configuration>'

%build
# Maven 4 removes the temporary consumer POM before XMvn installs the reactor.
%mvn_build -j -- -Dmaven.consumer.pom=false

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
