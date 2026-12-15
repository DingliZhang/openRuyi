# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           relaxng-datatype-java
Version:        2011.1
Release:        %autorelease
Summary:        RELAX NG datatype interfaces for Java
License:        BSD-3-Clause
URL:            https://relaxng.org/
VCS:            git:https://github.com/java-schema-utilities/relaxng-datatype.git
#!RemoteAsset:  sha256:bca3509ed30aacbb6bf6cbc5108d1f19fec40c0db7f01e22c38a3213ffc98167
Source0:        https://codeload.github.com/java-schema-utilities/relaxng-datatype-java/tar.gz/refs/tags/relaxngDatatype-%{version}#/%{name}-relaxngDatatype-%{version}.tar.gz
# The Git tag omits the license distributed in the original release.
#!RemoteAsset:  sha256:fadcb521a8a49f3a9bd49a494738d7e96650f7c02cd05502a337fe70d0df0cef
Source1:        https://src.fedoraproject.org/rpms/relaxng-datatype-java/raw/f42/f/copying.txt#/relaxng-copying.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
This API lets XML schema validators work with pluggable datatype libraries
and validate text as a stream.

%prep
%autosetup -n %{name}-relaxngDatatype-%{version}
%pom_xpath_remove pom:build/pom:extensions
cp -p %{SOURCE1} COPYING

# Export the interfaces imported by the MSV bundles.
%pom_xpath_set pom:project/pom:packaging bundle
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Export-Package>org.relaxng.datatype.*</Export-Package>
    </instructions>
  </configuration>'

%files -f .mfiles
%license COPYING

%changelog
%autochangelog
