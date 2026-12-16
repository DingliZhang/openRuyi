# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-sec-dispatcher
Version:        2.0
Release:        %autorelease
Summary:        Credential decryption for Maven
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-sec-dispatcher
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:5c94eafac7562b3f27f89c9e6fa5bdf291cad3172cd31fd5b8faf65b4d517a92
Source0:        %{fedora_source}/plexus-sec-dispatcher.tar.zst/sha512/8f558e281e3df28187b2d305648f56b42efad127dc0a481b2ac0fe2c0146491bc1053ead3f920f4aa153d67e394c34bcc6afe46aee5ab74799dcf6baf4dd20f6/plexus-sec-dispatcher.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-cipher)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
%endif

%description
Credential decryption for Maven.

%prep
%autosetup -n downstream/plexus-sec-dispatcher

cp -p %{SOURCE1} .
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.codehaus.plexus</groupId>'
%mvn_alias org.codehaus.plexus: org.sonatype.plexus:

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
