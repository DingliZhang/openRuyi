# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jquery-webjar
Version:        3.7.1
Release:        %autorelease
Summary:        jQuery resources for JVM web applications
License:        MIT
URL:            https://github.com/webjars/jquery
VCS:            git:https://github.com/webjars/jquery.git
#!RemoteAsset:  sha256:f6608ce21a9f6f0abf6ba247e968c526299a134248be42c81653d7d84aad91a5
Source0:        https://codeload.github.com/webjars/jquery/tar.gz/refs/tags/jquery-%{version}#/webjars-jquery-%{version}.tar.gz
#!RemoteAsset:  sha256:68a9f787516da47c680e09c187bcbac4536b6f85d90eb882844e12919e583f53
Source1:        https://registry.npmjs.org/jquery/-/jquery-%{version}.tgz

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  tar

%description
The jQuery distribution scripts, source maps, and RequireJS configuration
in the WebJars resource layout.

%prep
%autosetup -n jquery-jquery-%{version}
tar -xf %{SOURCE1} package/dist package/LICENSE.txt
cp -p package/LICENSE.txt LICENSE-jquery.txt
cp -p package/dist/* src/main/resources/

# Replace the release-time CDN downloads with the matching jQuery source tree.
%pom_remove_parent
%pom_xpath_remove pom:project/pom:build/pom:plugins
%pom_xpath_remove pom:project/pom:build/pom:extensions
%pom_xpath_set pom:project/pom:build/pom:resources/pom:resource/pom:targetPath META-INF/resources/webjars/jquery/%{version}

%check
jar tf target/jquery-%{version}.jar > target/jar-contents
for resource in src/main/resources/*; do
    grep -Fx "META-INF/resources/webjars/jquery/%{version}/${resource##*/}" target/jar-contents
done

%files -f .mfiles
%doc README
%license LICENSE-jquery.txt

%changelog
%autochangelog
