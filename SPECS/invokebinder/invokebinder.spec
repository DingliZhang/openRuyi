# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           invokebinder
Version:        1.12
Release:        %autorelease
Summary:        Java method handle composition library
License:        Apache-2.0
URL:            https://github.com/headius/invokebinder
VCS:            git:https://github.com/headius/invokebinder.git
#!RemoteAsset:  sha256:91eeee5a3b765fad4b4a2f4c0e79601567bf97f65f8ff5010665afa2487da820
Source0:        https://codeload.github.com/headius/invokebinder/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
InvokeBinder provides a fluent API for composing and adapting Java
method handles. It supports argument conversion, filtering and binding.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit

# Use the oldest Java source level supported by the default JDK.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 1.8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 1.8

%files -f .mfiles
%doc README.markdown
%license LICENSE

%changelog
%autochangelog
