# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           doxia-sitetools
Version:        2.2.0
Release:        %autorelease
Summary:        Maven Doxia site models and rendering tools
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/doxia-sitetools/
VCS:            git:https://github.com/apache/maven-doxia-sitetools.git
#!RemoteAsset:  sha256:a6ac3e077b509ad008262ad12e7dd38e85d95add3e2d0a92a0c3137132b572a1
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-sitetools-%{version}-source-release.zip
BuildArch:      noarch

# Modello builds its own documentation with Doxia.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
%endif
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-core)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xhtml5)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.apache.velocity.tools:velocity-tools-generic)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-i18n)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  unzip

%description
Doxia Sitetools models describe Maven site navigation, branding, layout, and
skin requirements. They include XML readers, writers, and inheritance support.

%package -n doxia-site-renderer
Summary:        Render Doxia documents and site skins to HTML

%description -n doxia-site-renderer
The Doxia Site Renderer merges Doxia documents with Velocity templates,
decoration, site skins and localization resources to generate HTML pages.

%package -n doxia-integration-tools
Summary:        Integrate Doxia site models with Maven plugins

%description -n doxia-integration-tools
Doxia Integration Tools connects Maven project information with site
decoration, localization, navigation, skins and publication settings.

%prep
%autosetup
# The release-only dependency audit inherits extra-enforcer-rules from
# maven-parent. Keep the renderer POM's Velocity exclusions in place.
%pom_remove_plugin :maven-enforcer-plugin doxia-site-renderer
%mvn_package :doxia-site-renderer renderer
%mvn_file :doxia-site-renderer doxia-site-renderer/doxia-site-renderer
%mvn_package :doxia-integration-tools integration
%mvn_file :doxia-integration-tools doxia-integration-tools/doxia-integration-tools

sed -i 's/\r$//' README.md

%build
# Only the model generators require the bootstrap Maven environment.
%{?jpb_env} xmvn -B -o -pl :doxia-site-model,:doxia-skin-model \
    -Dmaven.consumer.pom=false generate-sources
for module in doxia-site-model doxia-skin-model; do
    %pom_remove_plugin :modello-maven-plugin "$module"
    mkdir -p "$module/src/main/java"
    cp -pr "$module/target/generated-sources/modello/." "$module/src/main/java/"
done

# Compile the site modules with the distribution plugins.
%if %{with bootstrap}
%undefine jpb_env
%endif
%mvn_build -j -f -- -pl :doxia-site-model,:doxia-skin-model,:doxia-site-renderer,:doxia-integration-tools \
    -am -Dmaven.consumer.pom=false

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files -n doxia-site-renderer -f .mfiles-renderer
%doc README.md
%license LICENSE NOTICE

%files -n doxia-integration-tools -f .mfiles-integration
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
