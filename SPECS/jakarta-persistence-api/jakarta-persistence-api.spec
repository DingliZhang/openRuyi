# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 3.2.0

Name:           jakarta-persistence-api
Version:        2.2.3
Release:        %autorelease
Summary:        Jakarta Persistence API for the javax.persistence namespace
License:        EPL-2.0 OR BSD-3-Clause
URL:            https://jakarta.ee/specifications/persistence/
VCS:            git:https://github.com/jakartaee/persistence.git
#!RemoteAsset:  sha256:52acb90ba08da87264dccac55bde62fb55f020eeab99200379b42d345a904f9a
Source0:        https://codeload.github.com/jakartaee/persistence/tar.gz/refs/tags/2.2-%{version}-RELEASE#/persistence-2.2-%{version}-RELEASE.tar.gz
#!RemoteAsset:  sha256:ddb5459be0368d132add899d044fccf9da7802f2dbb54354c5f4a77ee6cfa2fd
Source1:        https://codeload.github.com/jakartaee/persistence/tar.gz/refs/tags/3.2-%{jakarta_version}-RELEASE#/persistence-3.2-%{jakarta_version}-RELEASE.tar.gz
Source2:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  reactor-pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Persistence 2.2 provides the javax.persistence annotations and
interfaces for mapping Java objects to a relational database.

%global javax_version %{version}

%package -n jakarta-persistence-api3
Version:        %{jakarta_version}
Summary:        Jakarta Persistence API for the jakarta.persistence namespace

%description -n jakarta-persistence-api3
Jakarta Persistence 3 provides mapping annotations, entity management
and query APIs in the jakarta.persistence namespace.

%prep
%autosetup -a 1 -n persistence-2.2-%{javax_version}-RELEASE
mv persistence-3.2-%{jakarta_version}-RELEASE jakarta
cp %{SOURCE2} reactor-pom.xml
%pom_remove_plugin :maven-enforcer-plugin api jakarta/api
%pom_remove_plugin :maven-javadoc-plugin api jakarta/api
# The tag stores the legal files at the root of the repository.
%pom_xpath_set pom:legal.doc.source '${project.basedir}/..' api

# Both releases publish the same coordinates. Keep the javax API as the
# default for Modello and select version 3 for jakarta.persistence imports.
%mvn_package :persistence-reactor __noinstall
%mvn_compat_version jakarta.persistence:jakarta.persistence-api:*::%{jakarta_version} 3 %{jakarta_version}
%mvn_package jakarta.persistence:jakarta.persistence-api:*::%{jakarta_version} jakarta

%files -n jakarta-persistence-api3 -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
