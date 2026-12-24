# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           snakeyaml
Version:        2.7
Release:        %autorelease
Summary:        YAML parser and emitter for Java
License:        Apache-2.0
URL:            https://bitbucket.org/snakeyaml/snakeyaml
VCS:            git:https://bitbucket.org/snakeyaml/snakeyaml.git
# The release commit has no public tag. Its POM matches the 2.7 release.
%global commit  4a5fe6a077a65904460664c71406d97e7e0ebde6
#!RemoteAsset:  sha256:10101d9aab3a613d1b5ade436fc31e3066b4f0fcb16d0a48e078a47ee26be229
Source0:        https://bitbucket.org/snakeyaml/snakeyaml/get/%{commit}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        snakeyaml.mf

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
SnakeYAML parses and emits YAML 1.1 and maps YAML data to Java objects.

%prep
%autosetup -n snakeyaml-snakeyaml-4a5fe6a077a6
cp -p %{SOURCE1} .

# Keep the Java 8 classes, Java 9 module descriptor and OSGi bundle headers.
%pom_xpath_set pom:project/pom:packaging jar
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[not(pom:artifactId='maven-compiler-plugin' or pom:artifactId='maven-surefire-plugin')]"
%pom_xpath_remove "pom:execution[pom:id='module-info-compile']/pom:configuration/pom:jdkToolchain"
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>snakeyaml.mf</manifestFile></archive></configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
