# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-i18n
Version:        1.2.1
Release:        %autorelease
Summary:        Internationalization component for Plexus
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-i18n
VCS:            git:https://github.com/codehaus-plexus/plexus-i18n.git
#!RemoteAsset:  sha256:9373240ab75d1d76d326e9bb005208700918c9c2a0ab95bfa48c5db1da7f8cf5
Source0:        https://codeload.github.com/codehaus-plexus/plexus-i18n/tar.gz/refs/tags/plexus-i18n-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Plexus I18N supplies locale selection, resource bundle lookup, and
internationalized message formatting to Maven plugins.

%prep
%autosetup -n plexus-i18n-plexus-i18n-%{version}
cp -p %{SOURCE1} LICENSE-2.0.txt

# Use the Sisu annotation processor to bootstrap the component index.
%pom_remove_plugin :sisu-maven-plugin
%pom_add_dep org.eclipse.sisu:org.eclipse.sisu.inject::provided
processor_path=$(xmvn-resolve -c org.eclipse.sisu:org.eclipse.sisu.inject javax.inject:javax.inject)
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . "
  <configuration>
    <proc>full</proc>
    <compilerArgs><arg>-processorpath</arg><arg>$processor_path</arg></compilerArgs>
    <annotationProcessors>
      <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
    </annotationProcessors>
  </configuration>"

%build -a
test -s target/classes/META-INF/sisu/javax.inject.Named

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
