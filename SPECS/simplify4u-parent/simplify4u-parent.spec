# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           simplify4u-parent
Version:        3.1.0
Release:        %autorelease
Summary:        Parent POM and version rules for Simplify4U builds
License:        Apache-2.0
URL:            https://www.simplify4u.org/
VCS:            git:https://github.com/s4u/parent.git
#!RemoteAsset:  sha256:79342a131fdcfc77f29a635d4ef34b8b5a54b1bcfa383393d110b0c4334454aa
Source0:        https://codeload.github.com/s4u/parent/tar.gz/refs/tags/v%{version}#/parent-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
This parent defines shared settings for Simplify4U Maven projects and
provides their version selection rules as a resource archive.

%prep
%autosetup -n parent-%{version}
%pom_xpath_remove pom:build/pom:extensions
# Drop upstream publication and policy executions, leaving plugin management intact.
for plugin in maven-enforcer-plugin maven-javadoc-plugin maven-source-plugin \
              maven-site-plugin maven-gpg-plugin sitemapxml-maven-plugin \
              maven-scm-publish-plugin maven-assembly-plugin; do
    %pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']"
done

# The upstream assembly.xml packages the contents of resources/ at the
# archive root. Build the same classifier with the system JAR plugin.
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . '
  <inherited>false</inherited>
  <executions>
    <execution>
      <id>version-rules</id>
      <phase>package</phase>
      <goals><goal>jar</goal></goals>
      <configuration>
        <classifier>resources</classifier>
        <classesDirectory>${project.basedir}/resources</classesDirectory>
      </configuration>
    </execution>
  </executions>'
%mvn_package :parent:jar:resources:

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
