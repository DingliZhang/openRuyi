# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname commons-collections

Name:           apache-commons-collections-3
Version:        3.2.2
Release:        %autorelease
Summary:        Apache Commons Collections 3
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
VCS:            git:https://github.com/apache/commons-collections.git
#!RemoteAsset:  sha256:070d94fe77969d8949bd129a618e6a7bee6b83b5b5db3ef3f983395a5428b914
Source0:        https://archive.apache.org/dist/commons/collections/source/%{srcname}-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Adapt two-argument remove methods to Java 8's Map interface.
# https://src.fedoraproject.org/rpms/apache-commons-collections/blob/rawhide/f/0001-Port-to-Java-8.patch
Patch0:         2000-port-commons-collections-to-java-8.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -P-jacoco,-animal-sniffer
BuildOption(build):  -DbuildNumber.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:39)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Apache Commons Collections 3 extends the Java Collections Framework
with additional collection types and algorithms.

%prep
%autosetup -n %{srcname}-%{version}-src -p1
%pom_remove_plugin :maven-antrun-plugin
# Compile the legacy API for Java 8 with the system JDK.
%pom_xpath_set pom:maven.compile.source 8
%pom_xpath_set pom:maven.compile.target 8
%pom_xpath_inject pom:properties '
  <maven.compiler.release>8</maven.compiler.release>
  <maven.compiler.source>8</maven.compiler.source>
  <maven.compiler.target>8</maven.compiler.target>
  <implementation.build>${project.version}</implementation.build>'
%pom_add_plugin :maven-antrun-plugin . \
    '<executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'

%pom_add_plugin :maven-enforcer-plugin . \
    '<executions><execution><id>enforce-maven-3</id><phase>none</phase></execution></executions>'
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
Bundle-SymbolicName: org.apache.commons.collections
Bundle-Name: Apache Commons Collections
Bundle-Version: %{version}
Bundle-License: https://www.apache.org/licenses/LICENSE-2.0.txt
Export-Package: org.apache.commons.collections.*;version="%{version}";-noimport:=true
-nouses: true
-reproducible: true
EOF

%mvn_file :commons-collections:jar:: commons-collections/commons-collections
%mvn_file :commons-collections:pom: commons-collections/commons-collections

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
