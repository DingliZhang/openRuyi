# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# These RPMs contain POMs only. Declare external parent POMs explicitly;
# each inheriting project declares the Maven plugins used in its build.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           maven-parent-40
Version:        40
Release:        %autorelease
Summary:        Apache Maven project parent POMs, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/maven/
VCS:            git:https://github.com/apache/maven-parent.git
#!RemoteAsset:  sha256:9e70e7ee6618ce1740b5c09c6860a8617c51a1738b754063076a44f00a81dd4f
Source0:        https://archive.apache.org/dist/maven/pom/maven-parent-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:30)
BuildRequires:  unzip
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:30)

%description
The Apache Maven parent reactor contains POMs used by Maven plugins,
extensions, shared components, skins, and Doxia tools.
This version can be installed alongside other releases.

%prep
%autosetup -n maven-parent-%{version}

# Keep plugin versions in pluginManagement for downstream Maven projects.
for plugin in maven-checkstyle-plugin maven-enforcer-plugin apache-rat-plugin; do
    %pom_xpath_remove -rf "pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']"
done
%pom_xpath_remove -rf "pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='spotless-maven-plugin']"

# The parent POM itself has no Mojo sources. Restore its configured plugin
# for inheriting projects before installing the POM.
cp -p maven-plugins/pom.xml maven-plugins/pom.xml.for-consumers
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-plugin-plugin']" maven-plugins

%mvn_compat_version org.apache.maven:maven-parent %{version}
%mvn_compat_version org.apache.maven.extensions:maven-extensions %{version}
%mvn_compat_version org.apache.maven.plugins:maven-plugins %{version}
%mvn_compat_version org.apache.maven.shared:maven-shared-components %{version}
%mvn_compat_version org.apache.maven.skins:maven-skins %{version}
%mvn_compat_version org.apache.maven.doxia:doxia-tools %{version}

%build -a
mv maven-plugins/pom.xml.for-consumers maven-plugins/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
