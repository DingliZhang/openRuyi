# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           basepom
Version:        72
Release:        %autorelease
Summary:        Shared Maven parent POMs for BasePOM projects
License:        Apache-2.0
URL:            https://github.com/basepom/basepom
VCS:            git:https://github.com/basepom/basepom.git
#!RemoteAsset:  sha256:8f92f814fb3edcab099a931e41aad38e6589057b79bab07741b1e74f0d29125f
Source0:        https://codeload.github.com/basepom/basepom/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)

%description
BasePOM provides the foundation, minimal and OSS parents for Java projects.
They define common Maven compiler, resource, archive and test settings.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Release archives have no Git metadata. Omit the random build identifier
# and the source and Javadoc attachments used for upstream publication.
%pom_xpath_remove '//pom:X-BasePOM-Build-Id | //pom:X-BasePOM-Git-Commit-Id' poms/foundation
for plugin in property-helper-maven-plugin git-commit-id-maven-plugin \
              maven-source-plugin maven-javadoc-plugin maven-scm-publish-plugin; do
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']" poms/foundation
done
# The verify-phase audits include Duplicate Finder itself. Do not inherit
# those release checks or the coverage agent into the plugin build.
for plugin in maven-dependency-plugin dependency-versions-check-maven-plugin \
              dependency-management-maven-plugin dependency-scope-maven-plugin \
              duplicate-finder-maven-plugin spotbugs-maven-plugin maven-pmd-plugin \
              maven-checkstyle-plugin jacoco-maven-plugin; do
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']" poms/foundation
done
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='license-maven-plugin']" poms/oss

%build
# The repository root is a release driver. These are the upstream POMs
# it publishes, in order of inheritance.
%mvn_artifact -Dtype=pom poms/foundation/pom.xml
%mvn_artifact -Dtype=pom poms/minimal/pom.xml
%mvn_artifact -Dtype=pom poms/oss/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
