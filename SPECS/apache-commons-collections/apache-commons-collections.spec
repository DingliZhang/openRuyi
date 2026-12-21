# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname commons-collections4

Name:           apache-commons-collections
Version:        4.6.0
Release:        %autorelease
Summary:        Apache Commons Collections 4
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
VCS:            git:https://github.com/apache/commons-collections.git
#!RemoteAsset:  sha256:d17c300a83dce3033ad6e75bed12f9f6397374e72422a4fa09e244ecd593640f
Source0:        https://archive.apache.org/dist/commons/collections/source/%{srcname}-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -P-jacoco,-animal-sniffer
BuildOption(build):  -DbuildNumber.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
The generic collection types and utilities in the
org.apache.commons.collections4 namespace.

%prep
%autosetup -n %{srcname}-%{version}-src
# Parent 48 sets the compiler encoding independently of the source
# encoding declared by Collections 4. Honor the module's UTF-8 sources.
%pom_xpath_inject pom:properties '
  <maven.compiler.release>8</maven.compiler.release>
  <commons.encoding>${project.build.sourceEncoding}</commons.encoding>'
%pom_add_plugin :maven-source-plugin . \
    '<executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" \
    '<executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-antrun-plugin . \
    '<executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'

%pom_add_plugin :maven-enforcer-plugin . \
    '<executions><execution><id>enforce-maven-3</id><phase>none</phase></execution></executions>'
%pom_remove_plugin :maven-site-plugin
%pom_add_plugin :maven-site-plugin . \
    '<executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-remote-resources-plugin . \
    '<executions><execution><id>default</id><phase>none</phase></execution></executions>'
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

# Felix Bundle Plugin needs Collections through Doxia. Run the Bnd
# Maven plugin directly in the normal process-classes phase.
%pom_add_plugin org.apache.felix:maven-bundle-plugin . \
    '<executions><execution><id>bundle-manifest</id><phase>none</phase></execution></executions>'
%pom_add_plugin biz.aQute.bnd:bnd-maven-plugin . '
  <executions><execution><goals><goal>bnd-process</goal></goals></execution></executions>
  <configuration><manifestPath>${commons.manifestfile}</manifestPath></configuration>'

cat > bnd.bnd <<'EOF'
Bundle-SymbolicName: org.apache.commons.commons-collections4
Bundle-Name: Apache Commons Collections
Bundle-Version: %{version}
Bundle-Vendor: The Apache Software Foundation
Bundle-License: https://www.apache.org/licenses/LICENSE-2.0.txt
Bundle-DocURL: https://commons.apache.org/proper/commons-collections/
Export-Package: org.apache.commons.collections4.*;version="%{version}"
Import-Package: org.apache.commons.codec.*;resolution:=optional,org.w3c.dom
-nouses: true
-reproducible: true
EOF

%mvn_file :commons-collections4:jar:: commons-collections4/commons-collections4
%mvn_file :commons-collections4:pom: commons-collections4/commons-collections4

sed -i 's/\r$//' RELEASE-NOTES.txt

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
