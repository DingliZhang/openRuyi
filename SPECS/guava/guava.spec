# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global failureaccess_version 1.0.3

%bcond bootstrap 1

Name:           guava
Version:        33.8.0
Release:        %autorelease
Summary:        Google core Java libraries, version 33
License:        Apache-2.0 AND CC0-1.0
URL:            https://github.com/google/guava
VCS:            git:https://github.com/google/guava.git
#!RemoteAsset:  sha256:051b81386baa644dab1a88555f74c301f271f8f496a5f6ff9530ca6bb7fe181f
Source0:        https://codeload.github.com/google/guava/tar.gz/refs/tags/v%{version}#/guava-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# Guava's full upstream test suite requires Truth, Jimfs, and Caliper.
BuildOption(build):  -j
BuildOption(build):  -f

# Maven and XMvn use Guava at runtime. The bootstrap toolchain
# supplies the bundle plugin and JUnit needed by the test library.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
%endif
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Guava provides immutable collections, caching, concurrency utilities,
graphs, hashing, and input/output utilities for Java.

# The failureaccess subpackage has its own upstream version.
%global guava_version %{version}

%package        failureaccess
Version:        %{failureaccess_version}
Summary:        Internal future failure access for Guava 33

%description    failureaccess
The support classes for accessing failures in Guava's future implementations.

%package        testlib
Summary:        Collection and concurrency test utilities for Guava 33

%description    testlib
Guava's test library for applications that implement or extend its collection
and concurrency interfaces.

%prep
%autosetup -n guava-%{guava_version}
%pom_remove_plugin -r :central-publishing-maven-plugin

# Build the JRE artifacts and generate the same multi-release JAR layouts.
%pom_disable_module guava-gwt
%pom_disable_module guava-tests
%pom_xpath_inject pom:modules '<module>futures/failureaccess</module>'
%pom_xpath_inject pom:parent '<relativePath>../..</relativePath>' futures/failureaccess
%pom_xpath_set pom:parent/pom:version %{guava_version}-jre futures/failureaccess

# Use the installed build JDK rather than the downloaded JDK toolchains.
%pom_remove_plugin -r org.mvnsearch:toolchains-maven-plugin
%pom_remove_plugin -r :maven-toolchains-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:jdkToolchain"
%pom_remove_plugin -r :javahome-resolver-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_xpath_remove pom:annotationProcessorPaths
sed -i '/<arg>-Xplugin:ErrorProne /d' pom.xml

# The empty Maven Central placeholder is only needed in repositories that
# allow a second JAR containing ListenableFuture to be pulled in.
%pom_remove_dep com.google.guava:listenablefuture guava

# Maven RPMs carry JAR and POM metadata through XMvn.
%pom_remove_plugin :build-helper-maven-plugin guava
%pom_xpath_remove "pom:execution[pom:id='gradle-module-metadata']" guava

%build -p
%mvn_compat_version :guava %{guava_version}-jre 33.4.8-jre
%mvn_compat_version :guava-bom %{guava_version}-jre
%mvn_compat_version :guava-parent %{guava_version}-jre
%mvn_compat_version :guava-testlib "" %{guava_version}-jre
%mvn_compat_version :failureaccess %{failureaccess_version}
%mvn_package :failureaccess failureaccess
%mvn_package :guava-testlib testlib

%files -f .mfiles
%doc README.md
%license LICENSE

%files failureaccess -f .mfiles-failureaccess
%license LICENSE

%files testlib -f .mfiles-testlib
%license LICENSE

%changelog
%autochangelog
