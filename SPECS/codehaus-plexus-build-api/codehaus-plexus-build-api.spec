# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           codehaus-plexus-build-api
Version:        1.2.0
Release:        %autorelease
Summary:        Plexus build context for Maven plugins
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-build-api
VCS:            git:https://github.com/codehaus-plexus/plexus-build-api.git
#!RemoteAsset:  sha256:47aae8f94b6fffd3ea0816eca79094541a28fbf35a9d0ac1fd6459196b30ee1b
Source0:        https://codeload.github.com/codehaus-plexus/plexus-build-api/tar.gz/refs/tags/plexus-build-api-%{version}#/plexus-build-api-plexus-build-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:13)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)

%description
The Codehaus build context lets Maven plugins track changes and report
diagnostics in an IDE. Its default implementation delegates to the
Sonatype build context for compatibility with existing integrations.

%prep
%autosetup -n plexus-build-api-plexus-build-api-%{version}

# The Sisu Maven plugin itself imports this API. Use the index processor
# from the Sisu runtime to register DefaultBuildContext during compilation.
%pom_remove_plugin :sisu-maven-plugin
%pom_add_dep org.eclipse.sisu:org.eclipse.sisu.inject::provided
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" \
    '<annotationProcessors>
       <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
     </annotationProcessors>'

# This tag contains no test sources. Let Surefire discover any tests
# and suppress only empty test archives.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:skipTests"
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']" \
    '<configuration><skipIfEmpty>true</skipIfEmpty></configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
