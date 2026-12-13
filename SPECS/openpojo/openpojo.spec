# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           openpojo
Version:        0.9.1
Release:        %autorelease
Summary:        Discovery and validation of Java bean properties
License:        Apache-2.0
URL:            https://github.com/OpenPojo/openpojo
VCS:            git:https://github.com/OpenPojo/openpojo.git
# The tag also contains two bundled JDK installers. Extract only sources
# and the test fixture generator from the following upstream archive.
# https://codeload.github.com/OpenPojo/openpojo/tar.gz/refs/tags/openpojo-0.9.1
# sha256 b840f28d2365f8cc7935fc8ea507fc09f3bb8c441d0bdeaf1e951a2431cf1406
# tar -C openpojo-openpojo-0.9.1 --sort=name --owner=0 --group=0 --numeric-owner --format=gnu --mode=u+rwX,go+rX,go-w --transform='s|^|openpojo-0.9.1/|' -cf - LICENSE README.md pom.xml scripts/createSampleJarZipFile.sh src | gzip -n -9 > openpojo-0.9.1.tar.gz
Source0:        %{name}-%{version}.tar.gz
Patch0:         jdk-access.patch
Patch1:         runtime-image.patch
Patch2:         asm9.patch
Patch3:         system-libraries.patch
Patch4:         reset-test-logger.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.testng:testng)

%description
OpenPojo discovers Java classes and validates their fields, constructors,
getters and setters with reusable rules and value generators.

%prep
%autosetup -p1
# Regenerate the sample classes using the upstream fixture sources.
sed -i 's/-source 1.5 -target 1.5/--release 8/g' scripts/createSampleJarZipFile.sh
(cd scripts && sh -e createSampleJarZipFile.sh)
%pom_xpath_set pom:properties/pom:jdk.target 8
%pom_remove_plugin :jacoco-maven-plugin
# The 0.9.1 reflection tests inspect private fields of JDK types.
%pom_xpath_set -- pom:argLine '-Xmx1024m --add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.util=ALL-UNNAMED --add-opens=java.base/java.util.concurrent=ALL-UNNAMED'
# Compile the sealed and abstract class samples with the Java 17 API.
%pom_add_plugin :maven-compiler-plugin . '
  <executions>
    <execution>
      <id>java17-testCompile</id>
      <phase>test-compile</phase>
      <goals><goal>testCompile</goal></goals>
      <configuration>
        <release>17</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/test/java17</compileSourceRoot>
        </compileSourceRoots>
      </configuration>
    </execution>
  </executions>'
%pom_change_dep org.ow2.asm:asm org.ow2.asm:asm:any
%pom_change_dep org.hamcrest:hamcrest-all org.hamcrest:hamcrest:any
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j:any
%pom_change_dep org.slf4j:slf4j-log4j12 org.slf4j:slf4j-reload4j:any

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
