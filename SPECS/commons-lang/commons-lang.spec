# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           commons-lang
Version:        2.6
Release:        %autorelease
Summary:        Apache Commons Lang libraries for the original org.apache.commons.lang API
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-lang/
VCS:            git:https://github.com/apache/commons-lang.git
#!RemoteAsset:  sha256:ea6f781522a3978a29fecca267965d1c2aab8a995fac9b1ef51fa151c5d55f73
Source0:        https://codeload.github.com/apache/commons-lang/tar.gz/refs/tags/LANG_2_6#/%{name}-%{version}.tar.gz
# Match SimpleDateFormat and avoid assuming an application URLClassLoader.
Patch2000:      2000-handle-modern-JDK-dates-and-class-loaders.patch
BuildArch:      noarch
BuildSystem:    maven
# The original enum package and its tests require pre-Java 5 language rules.
# Reflection tests inspect private fields in java.lang.
BuildOption(build):  -j -- -Dmaven.compile.source=1.4 -Dmaven.compile.target=1.4 -Dcommons.compiler.fork=true -Dcommons.compiler.javac=%{_bindir}/ecj -DargLine=--add-opens=java.base/java.lang=ALL-UNNAMED

BuildRequires:  ecj
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:17)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit3)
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
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . \
    '<configuration><compilerArgs><arg>-bootclasspath</arg><arg>${project.basedir}/api8</arg><arg>-nowarn</arg></compilerArgs></configuration>'
# Install the distribution license resources without the publishing goals.
%pom_add_plugin org.apache.maven.plugins:maven-remote-resources-plugin . \
    '<executions><execution><id>default</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.maven.plugins:maven-antrun-plugin . \
    '<executions><execution><id>javadoc.resources</id><phase>none</phase></execution></executions>'
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

%check
jar tf target/%{name}-%{version}.jar > contents
for entry in StringEscapeUtils enum/Enum enums/Enum; do
    grep -Fx "org/apache/commons/lang/$entry.class" contents
done
unzip -p target/%{name}-%{version}.jar META-INF/MANIFEST.MF | grep -F 'Bundle-SymbolicName: org.apache.commons.lang'

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
