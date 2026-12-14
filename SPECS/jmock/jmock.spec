# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jmock
Version:        2.13.1
Release:        %autorelease
Summary:        Mock object library for Java
License:        BSD-3-Clause
URL:            https://jmock.org/
VCS:            git:https://github.com/jmock-developers/jmock-library.git
#!RemoteAsset:  sha256:20429c231052c04e10a740770c136846344fd3bdfe14b5448629764cf20a98bc
Source0:        https://codeload.github.com/jmock-developers/jmock-library/tar.gz/refs/tags/%{version}#/jmock-library-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.auto.service:auto-service-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(javax.xml.ws:jaxws-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.apache-extras.beanshell:bsh)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jarsigner-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
jMock lets Java tests describe interactions between objects and verify
that collaborators receive the expected calls.

%package junit
Summary:        jMock integration with JUnit 3 and 4

%description junit
jMock support for JUnit 3 and 4 tests, including the legacy CGLIB backend.

%package junit5
Summary:        jMock extension for JUnit Jupiter

%description junit5
This extension creates and verifies mock objects in JUnit Jupiter tests.

%prep
%autosetup -n jmock-library-%{version}
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin testjar
%pom_remove_plugin :versions-maven-plugin jmock jmock-{example,imposters,imposters-tests,junit3,junit4,junit5,legacy}
%pom_change_dep com.google.code.findbugs:annotations com.google.code.findbugs:jsr305 testjar
%pom_xpath_set 'pom:dependency[pom:artifactId="jmock-testjar"]/pom:scope' test jmock

# Compile the mixed Java/Scala fixture with the packaged Scala compiler.
%pom_remove_plugin :scala-maven-plugin jmock-imposters-testdata
# The legacy CGLIB tests access ClassLoader.defineClass and private File constructors.
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin jmock-imposters-tests '
    <configuration>
        <argLine>--add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.io=ALL-UNNAMED</argLine>
    </configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin jmock-junit5 '
    <configuration>
        <annotationProcessors>
            <annotationProcessor>com.google.auto.service.processor.AutoServiceProcessor</annotationProcessor>
        </annotationProcessors>
    </configuration>'

# ClassImposteriserTests loads a signed test fixture. Sign it after the
# dependency plugin has saved the unsigned copy, using a disposable key.
%pom_add_plugin org.apache.maven.plugins:maven-jarsigner-plugin testjar '
    <executions>
        <execution>
            <phase>verify</phase>
            <goals><goal>sign</goal></goals>
        </execution>
    </executions>
    <configuration>
        <keystore>${project.basedir}/fixture.p12</keystore>
        <alias>fixture</alias>
        <storepass>fixture</storepass>
    </configuration>'

%mvn_package :jmock-testjar __noinstall
%mvn_package :jmock-imposters-testdata __noinstall
%mvn_package :jmock-imposters-tests __noinstall
%mvn_package :jmock-example __noinstall
%mvn_package ':*:jar:tests:' __noinstall
%mvn_package :jmock-legacy junit
%mvn_package :jmock-junit3 junit
%mvn_package :jmock-junit4 junit
%mvn_package :jmock-junit5 junit5

%build -p
keytool -genkeypair -alias fixture -keyalg RSA -dname "CN=jMock tests" \
    -keystore testjar/fixture.p12 -storepass fixture
pushd jmock-imposters-testdata
mkdir -p target/classes
src=src/main/scala/org/jmock/testdata/scalaexample
javac --release 8 -d target/classes "$src/FieldOnly.java"
scalac -release:8 -classpath target/classes -d target/classes "$src/BadlyAnnotated.scala"
popd

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%files junit -f .mfiles-junit
%license LICENSE.txt

%files junit5 -f .mfiles-junit5
%license LICENSE.txt

%changelog
%autochangelog
