# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-bundle-plugin
Version:        5.1.9
Release:        %autorelease
Summary:        Maven plugin for building OSGi bundles
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:e088d729fb01938091207153d8e98a503edca6ed4efd6438f375386e952d16d6
Source0:        https://archive.apache.org/dist/felix/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:7)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.bundlerepository)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.utils)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-site-renderer)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.jdom:jdom)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.metatype)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
BuildRequires:  unzip

%description
The Apache Felix Maven Bundle Plugin builds OSGi bundles, generates
manifests and baseline reports, and maintains bundle repositories.

%prep
%autosetup

%pom_xpath_replace "pom:project/pom:parent/pom:relativePath" '<relativePath/>'
%pom_remove_plugin org.apache.rat:apache-rat-plugin
# The invoker suite starts separate Maven projects with a test repository.
%pom_remove_plugin :maven-invoker-plugin
%pom_change_dep org.eclipse.aether:aether-impl org.apache.maven.resolver:maven-resolver-impl:1.9.22:test
# ManifestPlugin reads the metatype documents location from the OSGi service API.
%pom_add_dep org.osgi:org.osgi.service.metatype:1.4.0

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml > target/plugin.xml
grep -F '<goal>bundle</goal>' target/plugin.xml
grep -F '<goal>baseline-report</goal>' target/plugin.xml
grep -F '<goal>index</goal>' target/plugin.xml
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc changelog.txt
%license LICENSE NOTICE

%changelog
%autochangelog
