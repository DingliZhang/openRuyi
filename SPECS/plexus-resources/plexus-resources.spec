# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-resources
Version:        1.5.0
Release:        %autorelease
Summary:        Resource loaders for Plexus components
License:        Apache-2.0 AND MIT
URL:            https://github.com/codehaus-plexus/plexus-resources
VCS:            git:https://github.com/codehaus-plexus/plexus-resources.git
#!RemoteAsset:  sha256:a9cbf956297ca48831c6f28d2e7afb9c45e2e3df0fb1e1a96cdda006c02cab30
Source0:        https://codeload.github.com/codehaus-plexus/plexus-resources/tar.gz/refs/tags/plexus-resources-%{version}#/plexus-resources-plexus-resources-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.0.2)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Plexus Resources resolves local files, URLs and class path resources for
Maven plugins and other users of the Plexus container.

%prep
%autosetup -n plexus-resources-plexus-resources-%{version}
# Use the split Plexus 4 API alongside plexus-xml. The default 3.x
# implementation still contains its own copy of the XML classes.
%pom_xpath_set "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='plexus-utils']/pom:version" 4.0.2
sed -n '/The MIT License/,/SOFTWARE\.$/s/^ \* \{0,1\}//p' \
    src/main/java/org/codehaus/plexus/resource/loader/URLResourceLoader.java > LICENSE-MIT

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-MIT

%changelog
%autochangelog
