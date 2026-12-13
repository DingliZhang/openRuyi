# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           doxia-site-renderer
Version:        1.11.1
Release:        %autorelease
Summary:        Render Doxia documents and site skins to HTML
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/doxia-sitetools/
VCS:            git:https://github.com/apache/maven-doxia-sitetools.git
#!RemoteAsset:  sha256:b5d1e30d32129af3d026a1347efb2005824c44cf1674716a21692f4a7698057a
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-sitetools-%{version}-source-release.zip
Source1:        SiteTemplateTest.java
# Backport the upstream move to Velocity Engine 2 and Velocity Tools 3.
Patch2000:      2000-backport-velocity-2.patch
# Run the renderer tests that use the distribution toolchain.
Patch2001:      2001-test-with-distribution-maven.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -pl :doxia-site-renderer -DjavaVersion=8 -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-core) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-decoration-model) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-logging-api) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xdoc) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xhtml) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xhtml5) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-skin-model) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sitetools:pom:) = %{version}
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.apache.velocity.tools:velocity-tools-generic)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-i18n)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)

%description
The Doxia Site Renderer merges Doxia documents with Velocity templates,
decoration, site skins and localization resources to generate HTML pages.

%prep
%autosetup -N -n doxia-sitetools-%{version}
sed -i 's/\r$//' pom.xml doxia-site-renderer/pom.xml \
  doxia-site-renderer/src/main/java/org/apache/maven/doxia/siterenderer/SkinResourceLoader.java
%autopatch -p1
install -Dpm 0644 %{SOURCE1} doxia-site-renderer/src/test/java/org/apache/maven/doxia/siterenderer/SiteTemplateTest.java
install -Dpm 0644 LICENSE doxia-site-renderer/src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE doxia-site-renderer/src/main/resources/META-INF/NOTICE

%check
jar tf doxia-site-renderer/target/%{name}-%{version}.jar > archive-entries
grep -Fx 'META-INF/plexus/components.xml' archive-entries
grep -Fx 'org/apache/maven/doxia/siterenderer/DefaultSiteRenderer.class' archive-entries
grep -Fx 'org/apache/maven/doxia/siterenderer/resources/default-site.vm' archive-entries

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
