# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the Plexus descriptor generator used by Doxia.
%bcond bootstrap 1

Name:           doxia-core
Version:        1.11.1
Release:        %autorelease
Summary:        Document processing engine and XHTML modules for Apache Doxia
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/
VCS:            git:https://github.com/apache/maven-doxia.git
#!RemoteAsset:  sha256:642f5646ff2cb9d7a9ca1f20897e6db96e6fc7985b0dfa7731e10b7126503c36
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-%{version}-source-release.zip
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
%endif
BuildRequires:  unzip
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-logging-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
Apache Doxia processes markup and generates formatted documents. This
package provides the processing engine and the XHTML modules for Maven
report generation.

%prep
%autosetup -n doxia-%{version}

%pom_disable_module doxia-logging-api
%pom_disable_module doxia-sink-api
%pom_disable_module doxia-test-docs
%pom_remove_dep -r :doxia-test-docs
%pom_remove_plugin -r :clirr-maven-plugin
%pom_remove_plugin -r :maven-scm-publish-plugin
# The Checkstyle execution inherited from Maven Parent is a source lint step.
%pom_add_plugin org.apache.maven.plugins:maven-checkstyle-plugin . \
    '<executions><execution><id>checkstyle-check</id><phase>none</phase></execution></executions>'
# The site plugin depends on Doxia and is only needed for site descriptors.
%pom_add_plugin org.apache.maven.plugins:maven-site-plugin . \
    '<executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'

%build
%mvn_build -j -f -- -pl :doxia-core,:doxia-module-xhtml,:doxia-module-xhtml5 -am \
    -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
