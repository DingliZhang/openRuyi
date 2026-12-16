# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           isorelax
Version:        20041111
Release:        %autorelease
Summary:        Java interfaces for XML document validation
License:        MIT
URL:            https://sourceforge.net/projects/iso-relax/
# VCS: No VCS link available
#!RemoteAsset:  sha256:bdf9b57853c097f83c31008d7a6056f4a92c00dbf39421fc5398ce7dbd753a3b
Source0:        https://deb.debian.org/debian/pool/main/i/isorelax/isorelax_%{version}.orig.tar.gz
# Jing carries the original ISO-RELAX license text.
#!RemoteAsset:  sha256:6996b4b85007a15d9383151fb33f279e35d53387f3adcebc1c7d8689ccbc6c37
Source1:        https://raw.githubusercontent.com/relaxng/jing-trang/V20241231/lib/isorelax.copying.txt
# Debian carries the Maven model and the JAXP getFeature and setFeature delegates.
#!RemoteAsset:  sha256:d3514254328a14d4038e385be25b57bf84828ff02db5c130da1aab68666044db
Source2:        https://deb.debian.org/debian/pool/main/i/isorelax/isorelax_%{version}-14.debian.tar.xz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  patch
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
ISO-RELAX supplies the Java API for RELAX Verifiers (JARV), SAX and DOM
helpers, the RELAX schema resources and an Ant task for validation.

%prep
%autosetup -a 2
%{__patch} -p1 --binary -i debian/patches/build
mkdir -p src/main/java src/main/resources/jp/gr/xml/relax
mv jp/gr/xml/relax/lib src/main/resources/jp/gr/xml/relax/
mv jp org src/main/java/
cp -p %{SOURCE1} COPYING
cp -p debian/pom.xml pom.xml
%pom_add_dep org.apache.ant:ant:any:provided
# Export the interfaces imported by the MSV bundles.
%pom_xpath_set pom:project/pom:packaging bundle
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Export-Package>org.iso_relax.*,jp.gr.xml.relax.*</Export-Package>
      <Import-Package>org.apache.tools.ant*;resolution:=optional,*</Import-Package>
    </instructions>
  </configuration>'

%files -f .mfiles
%license COPYING

%changelog
%autochangelog
