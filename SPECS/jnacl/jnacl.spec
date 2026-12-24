# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The Maven release commit has the published POM. The v1.0 tag predates it.
%global commit 3f61ee48cfb0b0cd569c4596023cd108b4f0403a

Name:           jnacl
Version:        1.0.0
Release:        %autorelease
Summary:        Java implementation of the NaCl library
License:        BSD-2-Clause
URL:            https://github.com/neilalexander/jnacl
VCS:            git:https://github.com/neilalexander/jnacl.git
#!RemoteAsset:  sha256:414de1bb24afd17b343567f3bc835c63e54b020a73c79091afd46b9cd829705c
Source0:        https://codeload.github.com/neilalexander/jnacl/tar.gz/%{commit}#/%{name}-%{commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.testng:testng)

%description
JNaCl provides a Java implementation of NaCl primitives used by
the JeroMQ messaging library.

%prep
%autosetup -n %{name}-%{commit}
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
# The two upstream tests use only the assertion API retained in AssertJ.
%pom_remove_dep org.easytesting:fest-assert
%pom_add_dep org.assertj:assertj-core::test
sed -i 's/org.fest.assertions.Assertions/org.assertj.core.api.Assertions/' \
    src/test/java/com/neilalexander/jnacl/*Test.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
