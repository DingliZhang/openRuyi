# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-jarsigner
Version:        3.1.0
Release:        %autorelease
Summary:        Apache Maven shared JAR signing and verification library
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-jarsigner/
VCS:            git:https://github.com/apache/maven-jarsigner.git
#!RemoteAsset:  sha256:79d3caab25ed456521b465c6c55318dcff380d38d75e36ecaf23f0246297adfa
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip
#!RemoteAsset:  sha256:7cd5f859eaecf01246418ad241d42a9f6043a66f3bd70d281e1b2dec1e760a79
Source1:        https://archive.apache.org/dist/maven/plugins/%{name}-plugin-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.sonatype.plexus:plexus-sec-dispatcher)
BuildRequires:  unzip

%description
The Maven shared Jarsigner component invokes the JDK jarsigner tool and
provides utilities for inspecting signed archives.

%package plugin
Summary:        Sign and verify JAR files from Maven
URL:            https://maven.apache.org/plugins/maven-jarsigner-plugin/

%description plugin
The Apache Maven Jarsigner Plugin exposes the sign and verify goals for
project artifacts, attached artifacts and archive directories.

%prep
%setup -q -c -a 1
mv %{name}-%{version} shared
mv %{name}-plugin-%{version} plugin
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.maven.shared</groupId>
  <artifactId>jarsigner-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules><module>shared</module><module>plugin</module></modules>
</project>
POM
%mvn_package :jarsigner-reactor __noinstall
%mvn_package :maven-jarsigner-plugin plugin
%pom_remove_plugin :jacoco-maven-plugin plugin
%pom_add_dep org.junit.jupiter:junit-jupiter-engine::test shared
%pom_add_dep org.codehaus.plexus:plexus-xml::test plugin

# Use a fresh test key and archives made from source files. JarSignerUtilTest
# exercises the removal of both signature entries and per-entry digests.
find shared plugin -name '*.jar' -delete
pushd shared
rm src/test/keystore
keytool -genkeypair -keyalg RSA -alias foo_alias -dname CN=Test \
    -keystore src/test/keystore -storetype JKS -storepass changeit -keypass key-passwd
jar --create --file src/test/simple.jar README.md
jar --create --file src/test/signed.jar README.md LICENSE NOTICE -C src/main java
jarsigner -keystore src/test/keystore -storepass changeit -keypass key-passwd \
    src/test/signed.jar foo_alias
sed -i 's/javax.persistence_2.0.5.v201212031355.jar/signed.jar/' \
    src/test/java/org/apache/maven/shared/jarsigner/JarSignerUtilTest.java
popd

# Regenerate the invoker fixtures, including the invalid-digest case.
cp shared/src/test/simple.jar plugin/src/it/archive-dir/src/main/resources/jars/included.jar
cp shared/src/test/simple.jar plugin/src/it/archive-dir/src/main/resources/jars/excluded.jar
cp shared/src/test/simple.jar plugin/src/it/attachment-selection/excluded.jar
cp shared/src/test/signed.jar plugin/src/it/verify-fail/tampered.jar
jar --update --file plugin/src/it/verify-fail/tampered.jar -C plugin README.md

%files -f .mfiles
%doc shared/README.md
%license shared/LICENSE shared/NOTICE

%files plugin -f .mfiles-plugin
%doc plugin/README.md
%license plugin/LICENSE plugin/NOTICE

%changelog
%autochangelog
