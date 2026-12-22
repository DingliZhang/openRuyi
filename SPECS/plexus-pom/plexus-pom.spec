# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-pom
Version:        29
Release:        %autorelease
Summary:        Parent POMs for the Codehaus Plexus projects
License:        Apache-2.0
URL:            https://codehaus-plexus.github.io/plexus-pom/
VCS:            git:https://github.com/codehaus-plexus/plexus-pom.git
#!RemoteAsset:  sha256:9f08450997c6dcd9a30df66bdb743c9de3e31e71616a552f1c7ce82ab20befa9
Source0:        https://codeload.github.com/codehaus-plexus/plexus-pom/tar.gz/refs/tags/plexus-%{version}#/plexus-pom-plexus-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
# Plexus Testing 1.1 inherits compiler options from Plexus 8.
#!RemoteAsset:  sha256:0a620e734de7535548f0fe821564ee29f821d708e57af49917f243f8be160765
Source8:        https://codeload.github.com/codehaus-plexus/plexus-pom/tar.gz/refs/tags/plexus-8#/plexus-pom-plexus-8.tar.gz
# Modello inherits a different plugin configuration and JUnit BOM.
#!RemoteAsset:  sha256:b8b4c52d3780590955bd73afde634176414547e624a3a2a7db0ac95a99367625
Source13:       https://codeload.github.com/codehaus-plexus/plexus-pom/tar.gz/refs/tags/plexus-13#/plexus-pom-plexus-13.tar.gz
#!RemoteAsset:  sha256:bd3e9b1ce2e86b3892c0dea44b64b37d4f5f1a21dd5665c4b4d008b462154945
Source16:       https://codeload.github.com/codehaus-plexus/plexus-pom/tar.gz/refs/tags/plexus-16#/plexus-pom-plexus-16.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.10.1)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.5)
# The RPM generator does not record imported BOMs in parent POMs.
Requires:       mvn(org.junit:junit-bom:pom:5.9.3)
Requires:       mvn(org.junit:junit-bom:pom:5.10.1)
Requires:       mvn(org.junit:junit-bom:pom:5.14.5)

%description
Common Maven dependency management and build configuration for Plexus
libraries and Modello.

%prep
%setup -q -c -a 8 -a 13 -a 16
cp -p %{SOURCE1} LICENSE
# Njord stages releases in remote Maven repositories.
%pom_xpath_remove pom:project/pom:build/pom:extensions plexus-pom-plexus-%{version}
# Keep dependency and plugin management intact. The inherited site
# descriptor, formatting and upstream toolchain checks do not run in the RPM build.
for parent in plexus-pom-plexus-*; do
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-site-plugin']" "$parent"
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" "$parent"
done
for parent in plexus-pom-plexus-13 plexus-pom-plexus-16; do
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile[pom:id='java11+']/pom:build/pom:plugins/pom:plugin[pom:artifactId='spotless-maven-plugin']" "$parent"
    %pom_xpath_remove "pom:project/pom:profiles/pom:profile[pom:id='java11+']/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-checkstyle-plugin']" "$parent"
done

%pom_xpath_remove "pom:profile[pom:id='java17+']/pom:build/pom:plugins/pom:plugin[pom:artifactId='spotless-maven-plugin']" plexus-pom-plexus-%{version}

%build
%mvn_compat_version org.codehaus.plexus:plexus:pom:%{version} "" %{version}
%mvn_compat_version org.codehaus.plexus:plexus:pom:16 16
%mvn_compat_version org.codehaus.plexus:plexus:pom:13 13
%mvn_compat_version org.codehaus.plexus:plexus:pom:8 8
%mvn_artifact -Dtype=pom plexus-pom-plexus-%{version}/pom.xml
%mvn_artifact -Dtype=pom plexus-pom-plexus-16/pom.xml
%mvn_artifact -Dtype=pom plexus-pom-plexus-13/pom.xml
%mvn_artifact -Dtype=pom plexus-pom-plexus-8/pom.xml

%files -f .mfiles
%doc plexus-pom-plexus-%{version}/README.md
%license LICENSE

%changelog
%autochangelog
