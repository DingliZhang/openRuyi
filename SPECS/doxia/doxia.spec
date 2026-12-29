# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           doxia
Version:        2.2.0
Release:        %autorelease
Summary:        Apache Doxia document processing components
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/
VCS:            git:https://github.com/apache/maven-doxia.git
#!RemoteAsset:  sha256:d235483f09a6db6b60f24b78e969b921720f81d00a34c94d4d9b15500fee9334
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-%{version}-source-release.zip
BuildArch:      noarch
# Modello builds its own documentation with Doxia.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
%endif
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  unzip

%description
Apache Doxia uses a common document model for reading and writing markup.
This package contains the sink API.

%package core
Summary:        Doxia document processing engine and site formats

%description core
Doxia provides the parsing and rendering engine for Maven reports.
The format modules handle APT, FML, XDoc and XHTML5.

%prep
%autosetup

%mvn_package :doxia-core core
%mvn_file :doxia-core doxia-core/doxia-core
%mvn_package :doxia-module* core
%mvn_file :{doxia-module*} doxia-core/@1

# Use the Sisu annotation processor to bootstrap the component index.
%pom_remove_plugin :sisu-maven-plugin
processor_path=$(xmvn-resolve -c org.eclipse.sisu:org.eclipse.sisu.inject javax.inject:javax.inject)
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . "
  <configuration>
    <proc>full</proc>
    <compilerArgs><arg>-processorpath</arg><arg>$processor_path</arg></compilerArgs>
    <annotationProcessors>
      <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
    </annotationProcessors>
  </configuration>"

%build
# Modello itself needs the dependency plugin, which uses Doxia reports.
# Bootstrap just the FML model and compile it with the distribution plugins.
fml=doxia-modules/doxia-module-fml
%{?jpb_env} xmvn -B -o -pl :doxia-module-fml -am -Dmaven.consumer.pom=false generate-sources
%pom_remove_plugin :modello-maven-plugin "$fml"
cp -pr "$fml/target/generated-sources/modello/." "$fml/src/main/java/"
%if %{with bootstrap}
%undefine jpb_env
%endif
modules=:doxia-core,:doxia-module-apt,:doxia-module-fml,:doxia-module-xdoc,:doxia-module-xhtml5
%mvn_build -j -f -- -pl "$modules" -am -Dmaven.consumer.pom=false
test -s doxia-core/target/classes/META-INF/sisu/javax.inject.Named
test -s "$fml/target/classes/META-INF/sisu/javax.inject.Named"

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files core -f .mfiles-core
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
