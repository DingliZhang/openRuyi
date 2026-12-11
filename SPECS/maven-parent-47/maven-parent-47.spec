# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-parent-47
Version:        47
Release:        %autorelease
Summary:        Apache Maven project parent POMs, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/maven/
VCS:            git:https://github.com/apache/maven-parent.git
#!RemoteAsset:  sha256:6a625c84c439a834d1e6cf4a1c69edc1e8d32bfae96236542a931fc73e03fa02
Source0:        https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/%{version}/maven-parent-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:37)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
BuildRequires:  unzip
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:37)
Requires:       mvn(org.junit:junit-bom:pom:5.14.2)

%description
The Apache Maven parent reactor contains POMs used by Maven plugins,
extensions, shared components, skins, and project documentation.
This version can be installed alongside other releases.

%prep
%autosetup -n maven-parent-%{version}

# Keep plugin versions in pluginManagement for downstream Maven projects.
for plugin in maven-checkstyle-plugin maven-enforcer-plugin apache-rat-plugin maven-site-plugin maven-dependency-plugin; do
    %pom_xpath_remove -rf "pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']"
done

%mvn_compat_version org.apache.maven:maven-parent %{version}
%mvn_compat_version org.apache.maven.extensions:maven-extensions %{version}
%mvn_compat_version org.apache.maven.plugins:maven-plugins %{version}
%mvn_compat_version org.apache.maven.shared:maven-shared-components %{version}
%mvn_compat_version org.apache.maven.skins:maven-skins %{version}
%mvn_compat_version org.apache.maven:docs %{version}
%mvn_compat_version org.apache.maven.plugins:maven-extensions-docs %{version}
%mvn_compat_version org.apache.maven.plugins:maven-plugins-docs %{version}
%mvn_compat_version org.apache.maven.shared:maven-shared-components-docs %{version}
%mvn_compat_version org.apache.maven.skins:maven-skins-docs %{version}

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
