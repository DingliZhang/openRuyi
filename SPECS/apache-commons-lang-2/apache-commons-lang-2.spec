# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global ecj_version 3.35

Name:           apache-commons-lang-2
Version:        2.6
Release:        %autorelease
Summary:        Apache Commons Lang libraries for the original org.apache.commons.lang API
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-lang/
VCS:            git:https://github.com/apache/commons-lang.git
#!RemoteAsset:  sha256:ea6f781522a3978a29fecca267965d1c2aab8a995fac9b1ef51fa151c5d55f73
Source0:        https://codeload.github.com/apache/commons-lang/tar.gz/refs/tags/LANG_2_6#/commons-lang-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Match SimpleDateFormat and avoid assuming an application URLClassLoader.
Patch2000:      2000-handle-modern-JDK-dates-and-class-loaders.patch

# The original enum package and its tests require pre-Java 5 language rules.
# Reflection tests inspect private fields in java.lang.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DargLine=--add-opens=java.base/java.lang=ALL-UNNAMED

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:17)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit3)
BuildRequires:  mvn(org.eclipse.jdt:ecj:%{ecj_version})
BuildRequires:  unzip
BuildRequires:  util-linux

%description
Commons Lang 2 provides string manipulation, reflection, number handling,
serialization and other utilities in the org.apache.commons.lang namespace.

%prep
%autosetup -n commons-lang-LANG_2_6 -p1
# Compile against the JDK's Java 8 API signatures. Newer Java releases add
# RandomGenerator.nextLong(long), which clashes with JVMRandom's static API.
mkdir api api8
unzip -q %{java_home}/lib/ct.sym '*8*/*/*.sig' -d api
for part in api/*8*/*; do
    cp -a "$part"/. api8/
done
find api8 -name '*.sig' -exec rename .sig .class {} +
# Use ECJ's Ant adapter for the original enum package. The forked javac
# backend requires a javac version string, which ECJ does not report.
%pom_add_plugin :maven-compiler-plugin . '
  <executions>
    <execution><id>default-compile</id><phase>none</phase></execution>
    <execution><id>default-testCompile</id><phase>none</phase></execution>
  </executions>'
%pom_add_plugin :maven-antrun-plugin . '
  <dependencies>
    <dependency>
      <groupId>org.eclipse.jdt</groupId>
      <artifactId>ecj</artifactId>
      <version>%{ecj_version}</version>
    </dependency>
  </dependencies>
  <executions>
    <execution><id>javadoc.resources</id><phase>none</phase></execution>
    <execution>
      <id>compile-with-ecj</id>
      <phase>compile</phase>
      <goals><goal>run</goal></goals>
      <configuration><target>
        <mkdir dir="target/classes"/>
        <javac compiler="org.eclipse.jdt.core.JDTCompilerAdapter" source="1.4" target="1.4"
               srcdir="src/main/java" destdir="target/classes" bootclasspath="api8"
               classpathref="maven.compile.classpath" includeantruntime="false"
               encoding="UTF-8" debug="true" nowarn="true"/>
      </target></configuration>
    </execution>
    <execution>
      <id>compile-tests-with-ecj</id>
      <phase>test-compile</phase>
      <goals><goal>run</goal></goals>
      <configuration><target>
        <mkdir dir="target/test-classes"/>
        <javac compiler="org.eclipse.jdt.core.JDTCompilerAdapter" source="1.4" target="1.4"
               srcdir="src/test/java" destdir="target/test-classes" bootclasspath="api8"
               classpathref="maven.test.classpath" includeantruntime="false"
               encoding="UTF-8" debug="true" nowarn="true"/>
      </target></configuration>
    </execution>
  </executions>'
# Install the distribution license resources without the publishing goals.
%pom_add_plugin :maven-remote-resources-plugin . \
    '<executions><execution><id>default</id><phase>none</phase></execution></executions>'
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
