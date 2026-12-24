# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           codehaus-plexus-build-api
Version:        1.5.0
Release:        %autorelease
Summary:        Plexus build context for Maven plugins
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-build-api
VCS:            git:https://github.com/codehaus-plexus/plexus-build-api.git
#!RemoteAsset:  sha256:8ea9ed15cad3fcd86a90a5c120720a76b884fb957ef582b9a674d216c396bbaa
Source0:        https://codeload.github.com/codehaus-plexus/plexus-build-api/tar.gz/refs/tags/plexus-build-api-%{version}#/plexus-build-api-plexus-build-api-%{version}.tar.gz
BuildArch:      noarch

# Maven Resources uses this API through Maven Filtering.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%endif

%description
The Codehaus build context lets Maven plugins track changes and report
diagnostics in an IDE. Its default implementation delegates to the
Sonatype build context for compatibility with existing integrations.

%prep
%autosetup -n plexus-build-api-plexus-build-api-%{version}

# Use the Sisu annotation processor to bootstrap the component index.
%pom_remove_plugin :sisu-maven-plugin
%pom_add_dep org.eclipse.sisu:org.eclipse.sisu.inject::provided
processor_path=$(%{?jpb_env} xmvn-resolve -c org.eclipse.sisu:org.eclipse.sisu.inject javax.inject:javax.inject)
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . "
  <configuration>
    <proc>full</proc>
    <compilerArgs><arg>-processorpath</arg><arg>$processor_path</arg></compilerArgs>
    <annotationProcessors>
      <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
    </annotationProcessors>
  </configuration>"

%build
%mvn_build -j -f
test -s target/classes/META-INF/sisu/javax.inject.Named

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
