# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-collections
Version:        3.2.2
Release:        %autorelease
Summary:        Apache Commons Collections 3
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
VCS:            git:https://github.com/apache/commons-collections.git
#!RemoteAsset:  sha256:070d94fe77969d8949bd129a618e6a7bee6b83b5b5db3ef3f983395a5428b914
Source0:        https://archive.apache.org/dist/commons/collections/source/%{name}-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -DbuildNumber.skip=true -Dmaven.compile.source=7 -Dmaven.compile.target=7 -Dmaven.compiler.release=7 -Dcommons.compiler.fork=true -Dcommons.compiler.javac=%{_libdir}/jvm/java-17-openjdk/bin/javac -Dcommons.surefire.java=%{_libdir}/jvm/java-17-openjdk/bin/java

BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:39)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  unzip

%description
Apache Commons Collections 3 extends the Java Collections Framework
with additional collection types and algorithms.

%package tests
Summary:        Apache Commons Collections 3 test classes
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(junit:junit)

%description tests
Reusable test classes for verifying Commons Collections implementations.

%prep
%autosetup -n %{name}-%{version}-src
# The newer AntRun invocation keeps the upstream test-framework archive.
sed -i -e 's/<tasks>/<target>/' -e 's|</tasks>|</target>|' pom.xml
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions><execution><id>enforce-maven-3</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.maven.plugins:maven-site-plugin . \
    '<executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-antrun-plugin']/pom:executions" \
    '<execution><id>javadoc.resources</id><phase>none</phase></execution>'
%pom_add_plugin org.apache.maven.plugins:maven-remote-resources-plugin . \
    '<executions><execution><id>default</id><phase>none</phase></execution></executions>'
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

# Retain the release bundle identity and exports before Bundle Plugin exists.
%pom_add_plugin org.apache.felix:maven-bundle-plugin . \
    '<executions><execution><id>bundle-manifest</id><phase>none</phase></execution></executions>'
install -d target/osgi
cat > target/osgi/MANIFEST.MF <<'MANIFEST'
Manifest-Version: 1.0
Bundle-ManifestVersion: 2
Bundle-SymbolicName: org.apache.commons.collections
Bundle-Name: Apache Commons Collections
Bundle-Version: %{version}
Bundle-License: https://www.apache.org/licenses/LICENSE-2.0.txt
Export-Package: org.apache.commons.collections;version="%{version}",
 org.apache.commons.collections.bag;version="%{version}",
 org.apache.commons.collections.bidimap;version="%{version}",
 org.apache.commons.collections.buffer;version="%{version}",
 org.apache.commons.collections.collection;version="%{version}",
 org.apache.commons.collections.comparators;version="%{version}",
 org.apache.commons.collections.functors;version="%{version}",
 org.apache.commons.collections.iterators;version="%{version}",
 org.apache.commons.collections.keyvalue;version="%{version}",
 org.apache.commons.collections.list;version="%{version}",
 org.apache.commons.collections.map;version="%{version}",
 org.apache.commons.collections.set;version="%{version}"
Require-Capability: osgi.ee;filter:="(&(osgi.ee=JavaSE)(version=1.7))"
MANIFEST

%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<executions><execution><id>test-classes</id><phase>package</phase><goals><goal>test-jar</goal></goals><configuration><archive combine.self="override"><manifest><addDefaultEntries>false</addDefaultEntries></manifest></archive></configuration></execution></executions>'

%mvn_package :%{name}:jar:tests: tests

%check
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"
jar tf target/%{name}-%{version}-tests.jar > test-jar-contents
grep -Fx org/apache/commons/collections/TestAllPackages.class test-jar-contents
unzip -p target/%{name}-%{version}-tests.jar META-INF/MANIFEST.MF > tests-manifest
test -z "$(sed -n '/^Bundle-SymbolicName:/p' tests-manifest)"
test -s target/%{name}-testframework-%{version}.jar

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%files tests -f .mfiles-tests
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
