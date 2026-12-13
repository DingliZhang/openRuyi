# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nashorn
Version:        15.7
Release:        %autorelease
Summary:        OpenJDK JavaScript engine for the Java scripting API
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/openjdk/nashorn
VCS:            git:https://github.com/openjdk/nashorn.git
#!RemoteAsset:  sha256:55c03189f9ab82fdc200dc66691df06309d0c9f2e1b066a187dc6aea6224e093
Source0:        https://codeload.github.com/openjdk/nashorn/tar.gz/refs/tags/release-%{version}#/%{name}-release-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Djvm=%{_jvmdir}/java-17-openjdk/bin/java

BuildRequires:  ant
BuildRequires:  java-17-openjdk-headless
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.testng:testng)

%description
Nashorn implements ECMAScript on the JVM. It registers the JavaScript
engine with JSR 223 and provides Java interoperability using Dynalink.

%prep
%autosetup -n %{name}-release-%{version}
# Ant compiles the Java module and runs the upstream nasgen transformer.
# Use system ASM modules. Surefire supplies TestNG for the Java tests.
sed -i -e '/<antcall target="get-testng"/d' \
       -e 's/ index="true"//' \
       -e '/<get dest="${deps.dir}"/,/<\/get>/d' make/nashorn/build.xml
mkdir -p build/nashorn/dependencies
ln -s %{_javadir}/objectweb-asm/asm{,-analysis,-commons,-tree,-util}.jar build/nashorn/dependencies/
sed -e 's/NASHORN_VERSION/%{version}/g' -e 's/ASM_VERSION/any/g' make/nashorn/nashorn-core.pom > pom.xml
# Surefire checks the numeric TestNG version before resolving the provider.
# Read the version requested by the Ant test harness.
testng_version=$(sed -n "s/^file.reference.testng.jar=.*testng-\([0-9.]*\)[.]jar$/\1/p" make/nashorn/project.properties)
%pom_add_dep "org.testng:testng:$testng_version:test"
%pom_xpath_inject pom:project '
  <build>
    <testSourceDirectory>test/nashorn/src</testSourceDirectory>
    <testResources>
      <testResource>
        <directory>test/nashorn/src</directory>
        <excludes><exclude>**/*.java</exclude></excludes>
      </testResource>
    </testResources>
  </build>'

# Preserve the version section produced by the upstream Ant jar task.
# Its JAR index would point to nashorn.jar instead of nashorn-core.jar.
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive>
      <manifestFile>target/classes/META-INF/MANIFEST.MF</manifestFile>
    </archive>
  </configuration>'

# Disambiguate TestNG 7 overloads without changing either expected value.
sed -i 's/Assert.assertEquals(e, Object)/Assert["assertEquals(Object, Object)"](e, Object)/' \
    test/nashorn/script/basic/JDK-8067139.js
sed -i '/dv.getFloat64/s/Assert.assertEquals/Assert["assertEquals(double, double, double)"]/' \
    test/nashorn/script/basic/dataview_getset.js
# The upstream Java tests run outside the two modules and use the
# internal package exports listed in the Ant build.
sed -n '/^test.module.imports.compile.time=/,/^$/p; /^test.module.imports.runtime=/,/^$/p' \
    make/nashorn/project.properties | sed -n '/--add-/s/ *\\$//p; /--add-/p' | uniq > test-exports

%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <useModulePath>false</useModulePath>
    <argLine>-Xmx1800m -XX:ActiveProcessorCount=4 --module-path build/nashorn/dependencies:build/nashorn/dist --add-modules org.openjdk.nashorn.shell @test-exports</argLine>
    <systemPropertyVariables>
      <test.fork.jvm.options>-ea -esa -Xmx768m -cp target/classes:target/test-classes:build/nashorn/dependencies/*:%{_javadir}/testng.jar</test.fork.jvm.options>
      <build.dir>build/nashorn</build.dir>
      <test.dir>test/nashorn</test.dir>
      <test.js.framework>test/nashorn/script/assert.js</test.js.framework>
      <test.js.roots>test/nashorn/script/basic test/nashorn/script/maptests test/nashorn/script/error test/nashorn/script/sandbox test/nashorn/script/trusted test/nashorn/script/nosecurity</test.js.roots>
      <test.basic.dir>test/nashorn/script/basic</test.basic.dir>
      <test.maptests.dir>test/nashorn/script/maptests</test.maptests.dir>
      <test.sandbox.dir>test/nashorn/script/sandbox</test.sandbox.dir>
      <test.trusted.dir>test/nashorn/script/trusted</test.trusted.dir>
      <parsertest.scripting>true</parsertest.scripting>
      <parserapitest.verbose>false</parserapitest.verbose>
    </systemPropertyVariables>
  </configuration>'

%build -p
ant -f make/nashorn/build.xml jar
mkdir -p target/classes
rmdir build/nashorn/test/classes
ln -s ../../../target/test-classes build/nashorn/test/classes
(cd target/classes && jar xf ../../build/nashorn/dist/nashorn.jar)

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE ADDITIONAL_LICENSE_INFO ASSEMBLY_EXCEPTION

%changelog
%autochangelog
