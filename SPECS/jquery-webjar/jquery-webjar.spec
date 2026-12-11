# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jquery-webjar
Version:        3.5.1
Release:        %autorelease
Summary:        jQuery resources for JVM web applications
License:        MIT
URL:            https://github.com/webjars/jquery
VCS:            git:https://github.com/webjars/jquery.git
#!RemoteAsset:  sha256:bc148eaff88305c36f5c38656129cd80ba2ec13fc5c1c1832a00218a620d6c33
Source0:        https://codeload.github.com/webjars/jquery/tar.gz/refs/tags/jquery-%{version}#/webjars-jquery-%{version}.tar.gz
#!RemoteAsset:  sha256:fd0777746021f1955e1c1fc37abfc1c8fef902ede842640672a594d022f8fe39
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
tar -xf %{SOURCE1} package/dist package/LICENSE.txt package/external/sizzle/LICENSE.txt
cp -p package/LICENSE.txt LICENSE-jquery.txt
cp -p package/external/sizzle/LICENSE.txt LICENSE-Sizzle.txt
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
%license LICENSE-jquery.txt LICENSE-Sizzle.txt

%changelog
%autochangelog
