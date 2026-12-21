# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           smallrye-common-annotation
Version:        2.22.2
Release:        %autorelease
Summary:        SmallRye Common annotations and utilities for WildFly and JBoss
License:        Apache-2.0
URL:            https://github.com/smallrye/smallrye-common
VCS:            git:https://github.com/smallrye/smallrye-common.git
#!RemoteAsset:  sha256:0c6cffeebd1b5cc0ed443057e46814a309c4242f43e2469a8c96c656744b73d4
Source0:        https://codeload.github.com/smallrye/smallrye-common/tar.gz/refs/tags/%{version}#/smallrye-common-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)

%description
Common annotations, assertions, CPU and operating system detection,
network utilities, functions, reference handling and expressions for
SmallRye libraries, WildFly Common and JBoss Threads.

%prep
%autosetup -n smallrye-common-%{version}
modules=(annotation constraint cpu expression function net os ref)
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build|/pom:project/pom:profiles|/pom:project/pom:dependencyManagement|/pom:project/pom:dependencies'
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${modules[*]} bom ',concat(' ',.,' ')))]"
# Reproduce the BOM builder's version map for the packaged reactor.
%pom_xpath_remove pom:build bom
versions=
for module in "${modules[@]}"; do
    versions+="<dependency><groupId>io.smallrye.common</groupId><artifactId>smallrye-common-$module</artifactId><version>%{version}</version></dependency>"
done
for proj in . bom; do
    %pom_xpath_inject pom:project "<dependencyManagement><dependencies>$versions</dependencies></dependencyManagement>" "$proj"
done
# Annotation processing is explicit on current javac.
%pom_xpath_remove -r 'pom:project/pom:build|pom:project/pom:profiles' "${modules[@]}"
%pom_remove_dep org.junit.jupiter:junit-jupiter expression
%pom_change_dep jakarta.enterprise:jakarta.enterprise.cdi-api ::any annotation
%pom_change_dep org.graalvm.sdk:nativeimage ::any:provided ref
%pom_change_dep org.jboss.logging:jboss-logging ::any constraint expression function net
%pom_change_dep org.jboss.logging:jboss-logging-annotations ::any:provided constraint expression function net
for module in constraint expression function net; do
    %pom_add_dep org.jboss.logging:jboss-logging-processor:any:provided "$module"
    %pom_add_plugin :maven-compiler-plugin "$module" '
      <configuration><annotationProcessors>
        <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
      </annotationProcessors></configuration>'
done

%build -a
# Preserve the Java 22 implementation selected by newer runtimes.
javac --release 22 -cp cpu/target/classes -d cpu/target/java22 \
    cpu/src/main/java22/io/smallrye/common/cpu/JDK22Specific.java
jar --update --file cpu/target/smallrye-common-cpu-%{version}.jar --release 22 -C cpu/target/java22 .

%files -f .mfiles
%doc README.adoc
%license LICENSE

%changelog
%autochangelog
