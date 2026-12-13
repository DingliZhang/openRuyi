# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           doxia-sitetools
Version:        1.11.1
Release:        %autorelease
Summary:        Decoration and skin models for Doxia sites
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/doxia-sitetools/
VCS:            git:https://github.com/apache/maven-doxia-sitetools.git
#!RemoteAsset:  sha256:b5d1e30d32129af3d026a1347efb2005824c44cf1674716a21692f4a7698057a
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-sitetools-%{version}-source-release.zip
# Build the upstream model modules with the distribution Maven toolchain.
Patch2000:      2000-build-model-archives-offline.patch
BuildArch:      noarch

# The model generator's own integration dependencies include Doxia.
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  unzip

%description
Doxia Sitetools models describe Maven site navigation, branding, layout, and
skin requirements. They include XML readers, writers, and inheritance support.

%prep
%autosetup -N
sed -i 's/\r$//' pom.xml doxia-decoration-model/pom.xml doxia-skin-model/pom.xml
%autopatch -p1

for module in doxia-decoration-model doxia-skin-model; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

%build
%mvn_build -j -- -pl :doxia-decoration-model,:doxia-skin-model -am -DjavaVersion=8 -Dmaven.compiler.release=8 -Dmaven.consumer.pom=false

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
