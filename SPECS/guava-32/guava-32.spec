# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           guava-32
Version:        32.1.3
Release:        %autorelease
Summary:        Google core libraries for Java
License:        Apache-2.0 AND CC0-1.0
URL:            https://github.com/google/guava
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:ed4bfcb56bfccaa75210ae59c0e06611e197d1c217b6530ed11774db5b2fb347
Source0:        %{fedora_source}/guava.tar.zst/sha512/f83283935692d24ee33778faed7d43f1327d3b7229fbbf36d60318b578364d60949b76f366722235320510db5b4774ee14aeb620e18d0d578683ca98b9057de1/guava.tar.zst
BuildArch:      noarch

BuildRequires:  jurand

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
%endif

%description
Google core libraries for Java.

%prep
%autosetup -n downstream/guava -p1

%pom_disable_module guava-gwt
%pom_disable_module guava-tests
%pom_disable_module guava-testlib
%pom_disable_module guava-bom
%pom_xpath_inject pom:modules "<module>futures/failureaccess</module>"
%pom_xpath_inject pom:parent "<relativePath>../..</relativePath>" futures/failureaccess
%pom_xpath_set pom:parent/pom:version %{version}-jre futures/failureaccess

# Avoid networked release plugins and bundle the runtime artifacts only.
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_xpath_remove pom:annotationProcessorPaths
%pom_xpath_remove "pom:profile[starts-with(pom:id, 'srczip-')]" guava
%pom_xpath_remove "pom:execution[pom:id='unpack-jdk-sources' or pom:id='gradle-module-metadata' or pom:id='attach-gradle-module-metadata']" guava
sed -i /Xplugin:ErrorProne/d pom.xml
%pom_remove_dep -r :listenablefuture
%pom_remove_dep -r :checker-qual
%pom_remove_dep -r :error_prone_annotations
%pom_remove_dep -r :j2objc-annotations
jurand -i -s -a guava guava-testlib \
    -p 'org[.]checkerframework[.]' \
    -p 'com[.]google[.]errorprone[.]annotations[.]' \
    -p 'com[.]google[.]j2objc[.]annotations[.]'

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
