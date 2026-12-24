# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jquery-webjar
Version:        4.1.0
Release:        %autorelease
Summary:        jQuery resources for JVM web applications
License:        MIT
URL:            https://github.com/jquery/jquery
VCS:            git:https://github.com/jquery/jquery.git
#!RemoteAsset:  sha256:f17352ee3103fd2fe614714eec592a404b10daf48a306cd8b8e9e96937117963
Source0:        https://maven.aliyun.com/repository/central/org/webjars/jquery/%{version}/jquery-%{version}.pom
#!RemoteAsset:  sha256:1cf3fd7020a7ba620a7cf7b7123312374ee1c169eb41a29d67ea4c9f9c15c187
Source1:        https://registry.npmjs.org/jquery/-/jquery-%{version}.tgz

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  tar

%description
The jQuery distribution scripts and source maps in the WebJars resource layout.

%prep
%autosetup -c -T
cp -p %{SOURCE0} pom.xml
tar -xf %{SOURCE1} package/dist package/LICENSE.txt package/README.md
dest=src/main/resources/META-INF/resources/webjars/jquery/%{version}
mkdir -p "$dest"
cp -pr package/dist/. "$dest/"

%files -f .mfiles
%doc package/README.md
%license package/LICENSE.txt

%changelog
%autochangelog
