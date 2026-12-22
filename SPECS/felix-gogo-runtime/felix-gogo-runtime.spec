# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.apache.felix.gogo.runtime

Name:           felix-gogo-runtime
Version:        1.2.0
Release:        %autorelease
Summary:        Apache Felix Gogo command runtime for OSGi
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:ae4a849ba13901ca6d58fc611b46081b944d1f5894bd30ba864931524ba1c24f
Source0:        https://downloads.apache.org/felix/%{artifact}-%{version}-source-release.zip
Source1:        bundle.bnd
Source2:        BuildGogoBundle.java
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bnd.util)
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.dto)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.service)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.service.cm)
BuildRequires:  mvn(org.osgi:org.osgi.service.component.annotations)
BuildRequires:  mvn(org.osgi:org.osgi.service.event)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.util.function)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Gogo provides a command interpreter and service APIs for OSGi applications.

%prep
%autosetup -n %{artifact}-%{version}
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.felix</groupId>'
%pom_xpath_set pom:project/pom:packaging jar
%pom_remove_plugin :maven-bundle-plugin
%pom_change_dep org.osgi:osgi.core org.osgi:org.osgi.core:any:provided
%pom_add_dep org.osgi:org.osgi.util.tracker:any:provided
%pom_xpath_inject "pom:project/pom:dependencies/pom:dependency[not(pom:version)]" '<version>any</version>'
%pom_xpath_inject "pom:project/pom:dependencies/pom:dependency[pom:artifactId='junit' or pom:artifactId='mockito-core']" '<scope>test</scope>'

%build -a
# Use Bndlib directly to avoid a build cycle with the Maven Bundle Plugin.
archive=target/%{artifact}-%{version}.jar
unzip -q "$archive" 'META-INF/maven/*' -d target/bundle-resources
bnd_classpath=$(xmvn-resolve \
    biz.aQute.bnd:biz.aQute.bndlib \
    biz.aQute.bnd:biz.aQute.bnd.util \
    org.osgi:org.osgi.dto \
    org.osgi:org.osgi.framework \
    org.osgi:org.osgi.resource \
    org.osgi:org.osgi.service.log \
    org.osgi:org.osgi.service.repository \
    org.osgi:org.osgi.util.function \
    org.osgi:org.osgi.util.promise \
    org.osgi:org.osgi.util.tracker \
    org.slf4j:slf4j-api | paste -sd:)
java -cp "$bnd_classpath" %{SOURCE2} %{SOURCE1} "$archive" %{version} \
    target/classes \
    $(xmvn-resolve org.osgi:org.osgi.namespace.service org.osgi:org.osgi.service.component.annotations org.osgi:org.osgi.service.event org.osgi:osgi.annotation org.osgi:org.osgi.core org.osgi:org.osgi.util.tracker)

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
