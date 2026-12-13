# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global fixture_commit 194727bbbc1fde89d4da34d2a213a68b0767a634

Name:           equalsverifier
Version:        3.19.4
Release:        %autorelease
Summary:        Verify Java equals and hashCode contracts
License:        Apache-2.0
URL:            https://jqno.nl/equalsverifier/
VCS:            git:https://github.com/jqno/equalsverifier.git
#!RemoteAsset:  sha256:21118bae724ec440e292cb1f527df8c092bcaf50ce0d5a165cbea9691b264741
Source0:        https://codeload.github.com/jqno/equalsverifier/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:df20232e1903ab1210654c4b87f3fbe7b3186404d7ac19f267bd54543088ed6d
Source1:        https://codeload.github.com/jqno/equalsverifier-signedjar-test/tar.gz/%{fixture_commit}#/%{name}-signedjar-test-%{fixture_commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -DdisableStaticAnalysis

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.tngtech.archunit:archunit-junit5)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jarsigner-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.eclipse.jdt:org.eclipse.jdt.annotation)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.openjfx:javafx-base)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
EqualsVerifier checks whether Java classes obey the equals and hashCode
contracts. The library contains implementations for multiple JDK levels
in a single multi-release JAR.

%prep
%autosetup -n %{name}-%{name}-%{version} -a 1
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_disable_module equalsverifier-test-kotlin
# Build only the main distribution that links system Byte Buddy and Objenesis.
%pom_disable_module equalsverifier-release-nodep
%pom_remove_plugin :maven-shade-plugin equalsverifier-core
%pom_remove_plugin :copy-rename-maven-plugin equalsverifier-release-main equalsverifier-release-verify
%pom_remove_plugin :build-helper-maven-plugin equalsverifier-release-main
%pom_xpath_set '/pom:project/pom:packaging' jar equalsverifier-release-main
%pom_change_dep net.jcip:jcip-annotations com.github.stephenc.jcip:jcip-annotations:any:test equalsverifier-core
# The persistence tests import jakarta.persistence, while Modello uses javax.
%pom_change_dep jakarta.persistence:jakarta.persistence-api jakarta.persistence:jakarta.persistence-api:3:test equalsverifier-core

# Rebuild the signed test dependency in the reactor with a disposable key.
rm -rf equalsverifier-core/lib
%pom_xpath_remove pom:repositories equalsverifier-core
mv %{name}-signedjar-test-%{fixture_commit} signed-test
# The assembly plugin traverses the first reactor project's modules.
# Give the test fixture the same parent so it cannot precede the root.
%pom_xpath_inject 'pom:profile[pom:id="modules-jdk21"]/pom:modules' '<module>signed-test</module>'
pushd signed-test
%pom_xpath_inject pom:project '
  <parent>
    <groupId>nl.jqno.equalsverifier</groupId>
    <artifactId>equalsverifier-parent</artifactId>
    <version>%{version}</version>
  </parent>'
rm .keystore
keytool -genkeypair -keyalg RSA -alias testFoncu -dname CN=Test \
    -keystore .keystore -storepass 123456 -keypass 123456
%pom_xpath_set pom:maven.compiler.source 8
%pom_xpath_set pom:maven.compiler.target 8
%pom_xpath_inject 'pom:execution[pom:id="sign"]' '<phase>package</phase>'
popd

# Check the main JAR and published POM using upstream release verification.
%pom_remove_dep :equalsverifier-nodep equalsverifier-release-verify
%pom_add_plugin org.apache.maven.plugins:maven-antrun-plugin:any equalsverifier-release-verify '
  <executions><execution>
    <phase>generate-test-resources</phase><goals><goal>run</goal></goals>
    <configuration><target>
      <copy file="${artifact.src.main}/.flattened-pom.xml" tofile="${artifact.dst}/equalsverifier-main.pom"/>
      <copy file="${artifact.src.main}/equalsverifier-${project.version}.jar" tofile="${artifact.dst}/equalsverifier-main.jar"/>
    </target></configuration>
  </execution></executions>'
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin:any equalsverifier-release-verify '
  <configuration><includes>
    <include>**/MainClassesJarTest.java</include>
    <include>**/MainPomTest.java</include>
  </includes></configuration>'

%mvn_package ':equalsverifier-*' __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
