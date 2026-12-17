# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           siv-mode
Version:        1.6.1
Release:        %autorelease
Summary:        Java implementation of the AES-SIV authenticated encryption mode
License:        MIT
URL:            https://github.com/cryptomator/siv-mode
VCS:            git:https://github.com/cryptomator/siv-mode.git
#!RemoteAsset:  sha256:045e8139ccc485a6eac85e5671672b88f0135ee101ade1e6a5d1aea8ef7121c5
Source0:        https://codeload.github.com/cryptomator/siv-mode/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.jetbrains:annotations)

%description
A Java implementation of the synthetic initialization vector mode
specified in RFC 5297. The library includes the AES-SIV API used by the
Nimbus OpenID Connect pairwise subject codec.

%prep
%autosetup
%pom_remove_plugin :versions-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_remove "pom:dependency[pom:scope='test']"

# Use the system Bouncy Castle module and remove the export stubs for
# the packages that would otherwise be copied into this JAR.
%pom_remove_plugin :maven-shade-plugin
%pom_xpath_remove "pom:dependency[pom:artifactId='bcprov-jdk18on']/pom:optional"
rm -r src/main/java/org/cryptomator/siv/org/bouncycastle
sed -i -e '/exports org.cryptomator.siv.org.bouncycastle/d' \
       -e 's/requires static org.bouncycastle.provider/requires org.bouncycastle.provider/' \
       src/main/java9/module-info.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
