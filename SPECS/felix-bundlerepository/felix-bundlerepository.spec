# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.apache.felix.bundlerepository


Name:           felix-bundlerepository
Version:        2.0.10
Release:        %autorelease
Summary:        Apache Felix OSGi Bundle Repository service
License:        Apache-2.0 AND MIT AND LicenseRef-openRuyi-Public-Domain
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:65b384165c46bc19d7f59ea77830bdfbbf6cd16ba7b15fe8845c2e0e196cf7ca
Source0:        https://archive.apache.org/dist/felix/%{artifact}-%{version}-source-release.tar.gz
Source1:        bundle.bnd
Source2:        BuildObrBundle.java
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bnd.util)
BuildRequires:  mvn(net.sf.kxml:kxml2)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.shell)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.gogo.runtime)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.service)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.utils)
BuildRequires:  mvn(org.apache.felix:org.osgi.service.obr)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.dto)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.service.cm)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.util.function)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(xmlpull:xmlpull)
BuildRequires:  unzip

%description
Apache Felix Bundle Repository reads and writes OSGi repository indexes,
resolves bundle requirements and provides repository commands and URL
handling in the OSGi framework.

%prep
%autosetup -n %{artifact}-%{version}
%pom_xpath_set pom:project/pom:parent/pom:version 9
%pom_xpath_set pom:project/pom:parent/pom:relativePath ''
%pom_xpath_set pom:project/pom:packaging jar
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin :maven-source-plugin
%pom_change_dep org.easymock:easymock :::test
# Supply the Repository 1.1 expression API through Bnd's adapter.
%pom_add_dep biz.aQute.bnd:biz.aQute.bndlib
sed -i 's/implements Repository$/extends aQute.bnd.osgi.repository.BaseRepository/' \
    src/main/java/org/apache/felix/bundlerepository/impl/OSGiRepositoryImpl.java
%pom_remove_plugin :apache-rat-plugin
%pom_remove_dep org.osgi:org.osgi.compendium
%pom_add_dep org.osgi:org.osgi.service.log
%pom_add_dep org.osgi:org.osgi.namespace.service:any:provided
%pom_add_dep org.osgi:org.osgi.service.repository:any:provided
%pom_add_dep org.osgi:org.osgi.service.cm:any:provided
%pom_add_dep org.osgi:org.osgi.util.promise:any:provided
%pom_add_dep xmlpull:xmlpull:1.2.0
%pom_xpath_inject "pom:project/pom:dependencies/pom:dependency[pom:artifactId='xmlpull']" '<optional>true</optional>'
cp -p %{_licensedir}/xmlpull/LICENSE.txt LICENSE.xmlpull

# The JDK provides the StAX implementation.
%pom_remove_dep org.codehaus.woodstox:woodstox-core-asl

%build -a
# Use Bndlib directly since the Maven Bundle Plugin depends on OBR.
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
    "$(xmvn-resolve org.apache.felix:org.apache.felix.utils)" \
    "$(xmvn-resolve org.apache.felix:org.apache.felix.gogo.runtime)" \
    "$(xmvn-resolve org.osgi:org.osgi.service.repository)" \
    "$(xmvn-resolve org.osgi:org.osgi.namespace.service)" \
    "$(xmvn-resolve org.apache.felix:org.apache.felix.shell)" \
    "$(xmvn-resolve org.apache.felix:org.osgi.service.obr)" \
    "$(xmvn-resolve net.sf.kxml:kxml2)" \
    "$(xmvn-resolve xmlpull:xmlpull)" \
    "$(xmvn-resolve org.osgi:org.osgi.core)" \
    "$(xmvn-resolve org.osgi:org.osgi.service.cm)" \
    "$(xmvn-resolve org.osgi:org.osgi.service.log)"

%files -f .mfiles
%doc doc
%license LICENSE LICENSE.kxml2 NOTICE LICENSE.xmlpull

%changelog
%autochangelog
