# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-parent-34
Version:        34
Release:        %autorelease
Summary:        Apache Maven project parent POMs, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/maven/
VCS:            git:https://github.com/apache/maven-parent.git
#!RemoteAsset:  sha256:cb7284197a62a35ef654b629dbf62388406fe097e01a2b55f7a02407207b4e05
Source0:        https://archive.apache.org/dist/maven/pom/maven-parent-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  unzip
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:23)

%description
The Apache Maven parent reactor contains POMs used by Maven plugins,
extensions, shared components, skins, Doxia tools, and resource bundles.
This version can be installed alongside other releases.

%prep
%autosetup -n maven-parent-%{version}

# Keep plugin versions in pluginManagement for downstream Maven projects.
for plugin in maven-checkstyle-plugin maven-enforcer-plugin apache-rat-plugin plexus-component-metadata; do
    %pom_xpath_remove -rf "pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']"
done
# The resource bundle goal does not produce an artifact in this parent reactor.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-remote-resources-plugin']" apache-resource-bundles

# Maven's Mojo annotations are required to compile plugins that inherit the POM.
%pom_change_dep :maven-plugin-annotations :::provided maven-plugins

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
%mvn_compat_version org.apache.apache.resources:apache-resource-bundles %{version}

%build -a
mv maven-plugins/pom.xml.for-consumers maven-plugins/pom.xml

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
