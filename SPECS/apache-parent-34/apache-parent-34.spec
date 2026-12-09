# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Build plugins are declared by packages that invoke Maven with this parent.
%global __maven_requires %{nil}

Name:           apache-parent-34
Version:        34
Release:        %autorelease
Summary:        Apache Software Foundation parent POM, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/asf/
VCS:            git:https://github.com/apache/maven-apache-parent.git
#!RemoteAsset:  sha256:920a838dd76dfb533d2ae5f900162d36aef49f4f21f279905ae15963c0c5bf8d
Source0:        https://archive.apache.org/dist/maven/pom/apache-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip

Requires:       javapackages-filesystem

%description
Version %{version} of the Apache Software Foundation parent POM. This
version installs alongside other parent versions for projects that
inherit its Maven build settings.

%prep
%autosetup -n apache-%{version}

for pom in pom.xml */pom.xml; do
    [ -f "$pom" ] || continue
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-checkstyle-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-checkstyle-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='spotless-maven-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='spotless-maven-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-dependency-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-dependency-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-invoker-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-invoker-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='jacoco-maven-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='jacoco-maven-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-site-plugin']" "$pom" || true
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-site-plugin']" "$pom" || true
done

%build
%mvn_compat_version org.apache:apache %{version}
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
