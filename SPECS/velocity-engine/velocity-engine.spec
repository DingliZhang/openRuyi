# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Reuse the Maven bootstrap dependencies while the toolchain is brought up.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           velocity-engine
Version:        2.3
Release:        %autorelease
Summary:        Apache Velocity template engine for Java
License:        Apache-2.0
URL:            https://velocity.apache.org/engine/
VCS:            git:https://github.com/apache/velocity-engine.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:25d7206b5caa7da0470802571363962597b3e6be2d3b31cba4233baa5034ad1c
Source0:        %{fedora_source}/velocity-engine.tar.zst/sha512/60cbd4d02524f8329907f9e30d6cb93953842fefb1f154a6114c9962de453e69fc4689c166cd0f7e30769153385e3f17acf433adab9ca6712a683fa3bed86bb5/velocity-engine.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif
BuildRequires:  mvn(org.apache.velocity:velocity-master:pom:4)

%description
Apache Velocity renders text templates from Java objects. It is used by
Maven resource processing and reporting plugins.

%prep
%autosetup -n downstream/%{name}

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf velocity-engine-core/target/velocity-engine-core-%{version}.jar > jar-contents
grep -Fx 'org/apache/velocity/app/VelocityEngine.class' jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
