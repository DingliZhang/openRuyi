# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn records a Java version for resource-only JARs with no class files.
%global __requires_exclude ^java-headless([[:space:]]|$)

Name:           apache-resource-bundles
Version:        1.8
Release:        %autorelease
Summary:        License and release templates for Apache Maven projects
License:        Apache-2.0
URL:            https://maven.apache.org/apache-resource-bundles/
VCS:            git:https://github.com/apache/maven-apache-resources.git
#!RemoteAsset:  sha256:1d34de37521aa505d18b379091785d0e7f9c8537274c0f85b814eacb732ac18a
Source0:        https://archive.apache.org/dist/maven/resources/apache-resource-bundles-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)

%description
Resource bundles used by Apache Maven projects to generate license files,
notices, and source release archives.

%prep
%autosetup

# Build the resource descriptors without the release checks from Maven Parent.
%pom_remove_parent
%pom_xpath_inject "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-remote-resources-plugin']" \
    '<version>3.1.0</version>'
%pom_disable_module resources-bundles-sample
%mvn_alias :apache-jar-resource-bundle org.apache:

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf jar/target/apache-jar-resource-bundle-%{version}.jar > bundle-contents
grep -Fx 'META-INF/maven/remote-resources.xml' bundle-contents
grep -Fx 'META-INF/LICENSE.vm' bundle-contents
grep -Fx 'META-INF/NOTICE.vm' bundle-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
