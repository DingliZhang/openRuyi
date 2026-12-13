# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global default_version 1.3
%global stylus_version 1.5

Name:           maven-default-skin
Version:        %{default_version}
Release:        %autorelease
Summary:        Default skin for Apache Maven reports
License:        Apache-2.0
URL:            https://maven.apache.org/skins/
VCS:            git:https://github.com/apache/maven-default-skin.git
#!RemoteAsset:  sha256:98b53e184a19add9705bf0981aa0672dd18536a1cd86ff6937b93380574b3a8c
Source0:        https://archive.apache.org/dist/maven/skins/maven-default-skin-%{default_version}-source-release.zip
#!RemoteAsset:  sha256:08ca8a4c044b22803de4859d0871db8daf6d786ae31d11ccea328c11e24c3ce2
Source1:        https://archive.apache.org/dist/maven/skins/maven-stylus-skin-%{stylus_version}-source-release.zip
Source2:        pom.xml
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.skins:maven-skins:pom:)
BuildRequires:  unzip

%description
Stylesheets and images used by the Maven reporting framework to render
standalone reports and project sites with the default Apache Maven skin.

%package -n maven-stylus-skin
Version:        %{stylus_version}
Summary:        Stylus skin for Apache Maven reports

%description -n maven-stylus-skin
The Stylus skin supplies stylesheets and images for Maven sites that
select Stylus in their site descriptor.

%prep
%autosetup -c -n maven-skins -a 1
mv maven-default-skin-%{default_version} default
mv maven-stylus-skin-%{stylus_version} stylus
cp -p %{SOURCE2} pom.xml

for skin in default stylus; do
    install -Dpm 0644 "$skin/LICENSE" "$skin/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 "$skin/NOTICE" "$skin/src/main/resources/META-INF/NOTICE"
done
%mvn_package :site-skins __noinstall
%mvn_package :maven-stylus-skin stylus
%mvn_file :maven-stylus-skin maven-stylus-skin/maven-stylus-skin

%files -f .mfiles
%license default/LICENSE default/NOTICE

%files -n maven-stylus-skin -f .mfiles-stylus
%license stylus/LICENSE stylus/NOTICE

%changelog
%autochangelog
