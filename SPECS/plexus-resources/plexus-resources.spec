# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-resources
Version:        1.3.0
Release:        %autorelease
Summary:        Resource loaders for Plexus components
License:        Apache-2.0 AND MIT
URL:            https://github.com/codehaus-plexus/plexus-resources
VCS:            git:https://github.com/codehaus-plexus/plexus-resources.git
#!RemoteAsset:  sha256:b43ee470cd18db6c8dc3acd3cb1e88e6a3e69e1110be44cb7f271e37e6716897
Source0:        https://codeload.github.com/codehaus-plexus/plexus-resources/tar.gz/refs/tags/plexus-resources-%{version}#/plexus-resources-plexus-resources-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-testing)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.0.2)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.simplify4u:slf4j-mock)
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
