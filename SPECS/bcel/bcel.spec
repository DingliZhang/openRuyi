# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The verifier needs Java 1.1 class files and Java 1.4 SWAP bytecode.
%global ecj_version 3.35

# Enable the additional JVM linkage test once kotlin-stdlib is packaged.
%bcond kotlin_tests 0

Name:           bcel
Version:        6.12.0
Release:        %autorelease
Summary:        Byte Code Engineering Library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-bcel/
VCS:            git:https://github.com/apache/commons-bcel.git
#!RemoteAsset:  sha256:08fafd3ef0cdb6a477be0c2bb3a62a87fe404b5b45bc1466996e7a656ce5872a
Source0:        https://archive.apache.org/dist/commons/bcel/source/bcel-%{version}-src.tar.gz
# Historical sources used only by the JustIce bytecode verifier tests.
#!RemoteAsset:  sha256:b50afcb7596db1f5dcf9b83963eed2614bad8ddd44192e0c7c7087af9d06aa23
Source1:        https://codeload.github.com/apache/commons-lang/tar.gz/refs/tags/LANG_2_0#/commons-lang-LANG_2_0.tar.gz
#!RemoteAsset:  sha256:1385f392459a4f6b719b333cb8f02c792a1656966aede148b96e06deb6268fe0
Source2:        https://downloads.sourceforge.net/project/wsdl4j/WSDL4J/1.5.3/wsdl4j-src-1.5.3.zip
BuildArch:      noarch
BuildSystem:    maven

# Adapt BCEL tests to the system library versions and module flags.
Patch0:         2000-bcel-system-tests.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -P!jacoco,!svn-buildnumber,!java-9-up
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:jna-platform)
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.jdt:ecj:%{ecj_version})
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(wsdl4j:wsdl4j)
BuildRequires:  unzip
BuildRequires:  util-linux
%if %{with kotlin_tests}
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
%endif

%description
Apache Commons BCEL provides classes for inspecting, generating and
transforming Java class files and verifying bytecode.

%prep
%autosetup -n bcel-%{version}-src -a 2 -p1
tar -xf %{SOURCE1}
%pom_xpath_set 'pom:properties/pom:ecj.version' %{ecj_version}

# Compile the test inputs with the Java 8 APIs in ct.sym. Lang uses "enum"
# as a package name and predates the RandomGenerator.nextLong(long) API.
mkdir api8 signatures
(
    cd signatures
    unzip -q %{java_home}/lib/ct.sym '*8*/java.base/*.sig' '*8*/java.sql/*.sig' '*8*/java.xml/*.sig'
    for base in *8*/java.*; do
        cp -r "$base"/. ../api8/
    done
)
find api8 -name '*.sig' -exec rename .sig .class {} +
# A JDK signature has concrete method declarations without Code attributes.
cp api8/java/lang/Exception.class src/test/resources/Exception.sig
rm wsdl4j-1_5_3/src/javax/xml/namespace/QName.java
for source in commons-lang-LANG_2_0/src/java wsdl4j-1_5_3/src; do
    dir=${source%%/src*}
    java -cp "$(xmvn-resolve org.eclipse.jdt:ecj:%{ecj_version})" org.eclipse.jdt.internal.compiler.batch.Main \
        -1.3 -target 1.1 -inlineJSR -g:source,lines -nowarn -bootclasspath api8 -d "$dir/classes" "$source"
    jar cf "$dir.jar" -C "$dir/classes" .
done
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
  <classpathDependencyExcludes>
    <classpathDependencyExclude>commons-lang:commons-lang</classpathDependencyExclude>
    <classpathDependencyExclude>wsdl4j:wsdl4j</classpathDependencyExclude>
  </classpathDependencyExcludes>
  <additionalClasspathElements>
    <additionalClasspathElement>${project.basedir}/commons-lang-LANG_2_0.jar</additionalClasspathElement>
    <additionalClasspathElement>${project.basedir}/wsdl4j-1_5_3.jar</additionalClasspathElement>
  </additionalClasspathElements>'


# Commons binds publication and license audit goals to the build lifecycle.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_xpath_inject 'pom:build/pom:plugins/pom:plugin[pom:artifactId="apache-rat-plugin"]' '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'
%pom_remove_plugin :maven-source-plugin
%pom_add_plugin :maven-source-plugin . '
  <executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'
# These attachments belong to the Apache source and binary distributions.
%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
# The annotation test reads javax.annotation.ManagedBean.
%pom_change_dep javax:javaee-api javax.annotation:javax.annotation-api:any:test
%pom_change_dep org.mockito:mockito-core org.mockito:mockito-core:any:test
%if %{without kotlin_tests}
%pom_remove_dep org.jetbrains.kotlin:kotlin-stdlib
%endif
%mvn_package ':*:jar:tests:' __noinstall

%build -a
# Derive the Java 9 descriptor from the Java 8 API and actual dependencies.
module_path="$(xmvn-resolve commons-io:commons-io):$(xmvn-resolve org.apache.commons:commons-lang3)"
jdeps --multi-release 9 --module-path "$module_path" \
    --generate-module-info module-src target/bcel-%{version}.jar
javac --release 9 --module-version %{version} --module-path "$module_path" \
    --patch-module org.apache.bcel=target/classes -d module-classes \
    module-src/org.apache.bcel/versions/9/module-info.java
jar --update --file target/bcel-%{version}.jar --release 9 -C module-classes module-info.class

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
