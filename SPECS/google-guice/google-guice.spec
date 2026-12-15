# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           google-guice
Version:        5.1.0
Release:        %autorelease
Summary:        Dependency injection framework for Java
License:        Apache-2.0
URL:            https://github.com/google/guice
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:0ee011ab9a26e8d5213090752fd15f7521310bcfba414c6d7e4e5041416398d7
Source0:        %{fedora_source}/guice.tar.zst/sha512/b8c21ba4669faff2b43c16b1dec00e163c7e926b6804196bc6b7bc020cd2b49db2d21e9cd4de7aa2680293e0af85be54b293eb4a3d461494a6ddce0601cf444e/guice.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(aopalliance:aopalliance)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.servlet:servlet-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
%endif

%description
Dependency injection framework for Java.

%prep
%autosetup -n downstream/guice -p1

# Build the core injection framework and use the system ASM library.
%pom_disable_module extensions
%pom_xpath_remove "pom:profile[pom:id='guice.with.jarjar']" core
%pom_remove_plugin :animal-sniffer-maven-plugin core
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_parent
%pom_add_dep com.google.code.findbugs:jsr305 core
# This annotation only affects static analysis.
sed -i '/import com.google.errorprone.annotations.CheckReturnValue;/d; /^@CheckReturnValue$/d' \
    core/src/com/google/inject/Key.java
%if %{with bootstrap}
# The bootstrap build omits the test-only Guava, OSGi, injection TCK and Truth suites.
%pom_remove_dep javax.inject:javax.inject-tck core
%pom_remove_dep com.google.guava:guava-testlib core
%pom_remove_dep biz.aQute:bnd core
%pom_remove_dep org.apache.felix:org.apache.felix.framework core
%pom_remove_dep com.google.truth:truth core
%endif
%mvn_alias :guice :::classes:
%mvn_file :guice google-guice/guice-classes google-guice/guice

%build
%if %{with bootstrap}
# The shared test harness requires Truth, the injection TCK and Guava testlib.
%mvn_build -j -f
%else
%mvn_build -j
%endif

%install
%mvn_install

%files -f .mfiles
%license COPYING

%changelog
%autochangelog
