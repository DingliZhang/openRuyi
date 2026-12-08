# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           slf4j
Version:        1.7.36
Release:        %autorelease
Summary:        Logging facade and bridges for Java
License:        MIT AND Apache-2.0
URL:            https://www.slf4j.org/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:a4781add6eb50aa084e0345fc89c56a169b600347dab9d761c19faa4ccf20910
Source0:        %{fedora_source}/slf4j.tar.zst/sha512/1af50e5ccab91200f3d48b1e69a6408bfcdf9d8c26baa4490533b8031c70977c11e0025eb3e4158102af699610a5e4c3ecdc87894c04a3a4c8a6b787e16ea213/slf4j.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif

%description
Logging facade and bridges for Java.

%prep
%autosetup -n downstream/slf4j -p1

# Keep the API, simple logger and Commons Logging bridge used by Maven.
%pom_disable_module integration
%pom_disable_module slf4j-site
%pom_disable_module slf4j-migrator
%pom_disable_module slf4j-ext
%pom_disable_module slf4j-android
%pom_disable_module slf4j-log4j12
%pom_disable_module slf4j-reload4j
%pom_disable_module slf4j-jcl
%pom_disable_module slf4j-jdk14
%pom_disable_module slf4j-nop
%pom_disable_module log4j-over-slf4j
%pom_disable_module jul-to-slf4j
%pom_disable_module osgi-over-slf4j
%pom_xpath_remove pom:extensions
%pom_remove_plugin -r :maven-javadoc-plugin

%if %{with bootstrap}
# The bootstrap test runner itself supplies an SLF4J binding.
sed -i '/public void testLogger()/i\    @org.junit.Ignore("The bootstrap runner supplies a binding")' \
    slf4j-api/src/test/java/org/slf4j/NoBindingTest.java
# The thread test can drop messages when the bootstrap runner captures stderr.
sed -i '/public void multiThreadedInitialization()/i\    @org.junit.Ignore("Bootstrap log capture changes initialization timing")' \
    slf4j-simple/src/test/java/org/slf4j/helpers/SimpleLoggerMultithreadedInitializationTest.java
%endif
%pom_xpath_set pom:properties/pom:required.jdk.version 8
sed -i -e 's/<tasks>/<target>/' -e 's@</tasks>@</target>@' slf4j-api/pom.xml

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
