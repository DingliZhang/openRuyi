# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global collections4_version 4.4

Name:           commons-collections
Version:        3.2.2
Release:        %autorelease
Summary:        Apache Commons Collections 3
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
VCS:            git:https://github.com/apache/commons-collections.git
#!RemoteAsset:  sha256:070d94fe77969d8949bd129a618e6a7bee6b83b5b5db3ef3f983395a5428b914
Source0:        https://archive.apache.org/dist/commons/collections/source/%{name}-%{version}-src.tar.gz
#!RemoteAsset:  sha256:2af935fa71a47c3bcd43ae8fb49526ca2035ae027bfeb758d16fee2d8b010a60
Source1:        https://archive.apache.org/dist/commons/collections/source/%{name}4-%{collections4_version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Both compiler executions enforce the API level with --release. Disable
# the inherited coverage and Animal Sniffer profiles for the offline build.
BuildOption(build):  -j -- -P-jacoco,-animal-sniffer -DbuildNumber.skip=true

BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:39)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:48)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.easymock:easymock)

%description
Apache Commons Collections 3 extends the Java Collections Framework
with additional collection types and algorithms.

%package tests
Summary:        Apache Commons Collections 3 test classes
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(junit:junit)

%description tests
Reusable test classes for verifying Commons Collections implementations.

%global collections_version %{version}
%package -n commons-collections4
Version:        %{collections4_version}
Summary:        Apache Commons Collections 4

%description -n commons-collections4
The generic collection types and utilities in the
org.apache.commons.collections4 namespace.

%package -n commons-collections4-tests
Version:        %{collections4_version}
Summary:        Test framework for Apache Commons Collections 4
Requires:       commons-collections4 = %{collections4_version}-%{release}

%description -n commons-collections4-tests
Test fixtures for clients of the Apache Commons Collections 4 API.

%prep
%autosetup -c -a 1
mv %{name}-%{collections_version}-src collections3
mv %{name}4-%{collections4_version}-src collections4
cat > pom.xml <<'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.commons</groupId>
  <artifactId>collections-build</artifactId>
  <version>%{collections_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>collections3</module>
    <module>collections4</module>
  </modules>
</project>
EOF

# Only the legacy API targets Java 7. Its AntRun task builds the
# upstream test framework with the same source and target settings.
pushd collections3
sed -i -e 's/<tasks>/<target>/' -e 's|</tasks>|</target>|' pom.xml
%pom_xpath_set pom:maven.compile.source 7
%pom_xpath_set pom:maven.compile.target 7
%pom_xpath_inject pom:properties '
  <maven.compiler.release>7</maven.compiler.release>
  <maven.compiler.source>7</maven.compiler.source>
  <maven.compiler.target>7</maven.compiler.target>
  <implementation.build>${project.version}</implementation.build>
  <commons.compiler.fork>true</commons.compiler.fork>
  <commons.compiler.javac>%{_jvmdir}/java-17-openjdk/bin/javac</commons.compiler.javac>
  <commons.surefire.java>%{_jvmdir}/java-17-openjdk/bin/java</commons.surefire.java>'
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-antrun-plugin']/pom:executions" \
    '<execution><id>javadoc.resources</id><phase>none</phase></execution>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<executions><execution><id>test-classes</id><phase>package</phase><goals><goal>test-jar</goal></goals><configuration><archive combine.self="override"><manifest><addDefaultEntries>false</addDefaultEntries></manifest></archive></configuration></execution></executions>'
popd

# Parent 48 sets the compiler encoding independently of the source
# encoding declared by Collections 4. Honor the module's UTF-8 sources.
%pom_xpath_inject pom:properties '
  <maven.compiler.release>8</maven.compiler.release>
  <commons.encoding>${project.build.sourceEncoding}</commons.encoding>' collections4
%pom_add_plugin :maven-source-plugin collections4 \
    '<executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'
# The classifier must not inherit the implementation bundle exports.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions/pom:execution[pom:goals/pom:goal='test-jar']" '
    <configuration>
      <archive combine.self="override"><manifestEntries>
        <Automatic-Module-Name>org.apache.commons.collections4</Automatic-Module-Name>
      </manifestEntries></archive>
    </configuration>' collections4
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" \
    '<executions><execution><id>rat-check</id><phase>none</phase></execution></executions>' collections4
%pom_add_plugin :maven-antrun-plugin collections4 \
    '<executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'

for module in collections3 collections4; do
    pushd "$module"
    %pom_xpath_inject pom:parent '<relativePath/>'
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
    popd
done

cat > collections3/bnd.bnd <<'EOF'
Bundle-SymbolicName: org.apache.commons.collections
Bundle-Name: Apache Commons Collections
Bundle-Version: %{collections_version}
Bundle-License: https://www.apache.org/licenses/LICENSE-2.0.txt
Export-Package: org.apache.commons.collections.*;version="%{collections_version}";-noimport:=true
-nouses: true
-reproducible: true
EOF
cat > collections4/bnd.bnd <<'EOF'
Bundle-SymbolicName: org.apache.commons.commons-collections4
Bundle-Name: Apache Commons Collections
Bundle-Version: %{collections4_version}.0
Bundle-Vendor: The Apache Software Foundation
Bundle-License: https://www.apache.org/licenses/LICENSE-2.0.txt
Bundle-DocURL: https://commons.apache.org/proper/commons-collections/
Export-Package: org.apache.commons.collections4.*;version="%{collections4_version}"
Import-Package: org.w3c.dom
-nouses: true
-reproducible: true
EOF

%mvn_package :collections-build __noinstall
%mvn_package :commons-collections:jar:tests: tests
%mvn_package :commons-collections4:jar:tests: tests4
%mvn_package :commons-collections4 core4
%mvn_file :commons-collections4:jar:: commons-collections4/commons-collections4
%mvn_file :commons-collections4:pom: commons-collections4/commons-collections4

%files -f .mfiles
%license collections3/LICENSE.txt collections3/NOTICE.txt

%files tests -f .mfiles-tests
%license collections3/LICENSE.txt collections3/NOTICE.txt

%files -n commons-collections4 -f .mfiles-core4
%doc collections4/README.md collections4/RELEASE-NOTES.txt
%license collections4/LICENSE.txt collections4/NOTICE.txt

%files -n commons-collections4-tests -f .mfiles-tests4
%license collections4/LICENSE.txt collections4/NOTICE.txt

%changelog
%autochangelog
