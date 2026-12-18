# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wildfly-common
Version:        1.5.4.Final
Release:        %autorelease
Summary:        Common utility classes for WildFly
License:        Apache-2.0
URL:            https://github.com/wildfly/wildfly-common
VCS:            git:https://github.com/wildfly/wildfly-common.git
#!RemoteAsset:  sha256:38e23b25535bbba09c75dd14391d7130c0bd9473c135648315b77ada503b93a1
Source0:        https://codeload.github.com/wildfly/wildfly-common/tar.gz/refs/tags/%{version}#/wildfly-common-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.jboss:jdk-misc)

%description
WildFly Common provides utility classes for networking, concurrency,
platform information, encoding and resource management.

%prep
%autosetup
# Native image substitutions are only used by the GraalVM image builder.
find src/main -name Substitutions.java -delete
%pom_remove_dep org.graalvm.sdk:graal-sdk
%pom_remove_dep com.oracle.substratevm:svm
%pom_remove_dep javax.annotation:javax.annotation-api
%pom_remove_plugin :maven-javadoc-plugin
# Assert and the reference reaper initialize JBoss message bundles at runtime.
%pom_xpath_remove "pom:dependency[pom:artifactId='jboss-logging']/pom:optional"
# The Java 8 implementation uses sun.misc.Unsafe.
%pom_add_dep org.jboss:jdk-misc:any:provided
# Select the logging processor explicitly on JDK 23 and later.
%pom_add_plugin :maven-compiler-plugin . '
  <configuration><annotationProcessors>
    <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
  </annotationProcessors></configuration>'
%pom_add_plugin :maven-jar-plugin . '
  <configuration><archive>
    <manifestFile>target/classes/META-INF/MANIFEST.MF</manifestFile>
    <manifestEntries><Multi-Release>true</Multi-Release></manifestEntries>
  </archive></configuration>'

%build -a
# Current JBoss Parent only discovers versioned source trees from Java 12.
for release in 9 11; do
    find "src/main/java$release" -name '*.java' | sort > sources.list
    javac --release "$release" -cp target/classes -d "target/java$release" @sources.list
    jar --update --file target/%{name}-%{version}.jar --release "$release" -C "target/java$release" .
done

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
