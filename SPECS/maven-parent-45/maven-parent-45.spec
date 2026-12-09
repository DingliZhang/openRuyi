# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Build plugins are declared by packages that invoke Maven with these parents.
%global __maven_requires %{nil}

Name:           maven-parent-45
Version:        45
Release:        %autorelease
Summary:        Apache Maven project parent POMs, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/maven/
VCS:            git:https://github.com/apache/maven-parent.git
#!RemoteAsset:  sha256:71839a357c1f972012821d9fc6590cc2b1caf44b3dcda99da1e042934633f7cf
Source0:        https://archive.apache.org/dist/maven/pom/maven-parent-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache:apache:pom:35)

Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:35)
Requires:       mvn(org.junit:junit-bom:pom:5.13.1)

%description
Version %{version} of the parent POMs used by Apache Maven packages. This
package installs alongside other versions of the parent POMs.

%prep
%autosetup -n maven-parent-%{version}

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
%mvn_compat_version org.apache.maven:maven-parent %{version}
%mvn_compat_version org.apache.maven.doxia:doxia-tools %{version}
%mvn_compat_version org.apache.maven.extensions:maven-extensions %{version}
%mvn_compat_version org.apache.maven.plugins:maven-plugins %{version}
%mvn_compat_version org.apache.maven.shared:maven-shared-components %{version}
%mvn_compat_version org.apache.maven.skins:maven-skins %{version}
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -Dtype=pom doxia-tools/pom.xml
%mvn_artifact -Dtype=pom maven-extensions/pom.xml
%mvn_artifact -Dtype=pom maven-plugins/pom.xml
%mvn_artifact -Dtype=pom maven-shared-components/pom.xml
%mvn_artifact -Dtype=pom maven-skins/pom.xml

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
