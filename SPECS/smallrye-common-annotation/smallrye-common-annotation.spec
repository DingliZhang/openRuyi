# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global ffm_version 0.6

Name:           smallrye-common-annotation
Version:        2.22.2
Release:        %autorelease
Summary:        SmallRye Common annotations and utilities for WildFly and JBoss
License:        Apache-2.0
URL:            https://github.com/smallrye/smallrye-common
VCS:            git:https://github.com/smallrye/smallrye-common.git
#!RemoteAsset:  sha256:0c6cffeebd1b5cc0ed443057e46814a309c4242f43e2469a8c96c656744b73d4
Source0:        https://codeload.github.com/smallrye/smallrye-common/tar.gz/refs/tags/%{version}#/smallrye-common-%{version}.tar.gz
# Common Net uses SmallRye FFM, whose API needs the Common CPU and OS
# modules. Build them in one reactor so the packages can bootstrap.
#!RemoteAsset:  sha256:072e45abf477e311e862fe9bb6d434032193fe395a54655683914830d81f89ac
Source1:        https://codeload.github.com/smallrye/smallrye-ffm/tar.gz/refs/tags/%{ffm_version}#/smallrye-ffm-%{ffm_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye.classfile:jdk-classfile-backport) >= 28
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-tools-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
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
%autosetup -n smallrye-common-%{version} -a 1
ffm=smallrye-ffm-%{ffm_version}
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
%pom_xpath_remove pom:project/pom:profiles "${modules[@]}"
%pom_xpath_remove pom:project/pom:build annotation constraint cpu expression function net
%pom_xpath_inject pom:project/pom:properties '<maven.compiler.release>17</maven.compiler.release>'
%pom_remove_dep org.junit.jupiter:junit-jupiter-engine cpu
%pom_remove_dep org.junit.jupiter:junit-jupiter net os
%pom_remove_dep org.junit.jupiter:junit-jupiter expression
%pom_change_dep jakarta.enterprise:jakarta.enterprise.cdi-api ::any annotation
%pom_change_dep org.graalvm.sdk:nativeimage ::any:provided ref
%pom_change_dep org.jboss.logging:jboss-logging ::any constraint expression function net
%pom_change_dep org.jboss.logging:jboss-logging-annotations ::any:provided constraint expression function net
for module in constraint expression function net; do
    %pom_add_plugin :maven-compiler-plugin "$module" '
      <configuration>
        <annotationProcessorPaths>
          <path>
            <groupId>org.jboss.logging</groupId>
            <artifactId>jboss-logging-processor</artifactId>
            <version>any</version>
          </path>
        </annotationProcessorPaths>
        <annotationProcessors>
          <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done

# The FFM plug-in runs between compilation and packaging and must also
# transform the generated classes in the networking module.
%pom_xpath_inject pom:project/pom:modules "<module>$ffm</module>"
%pom_remove_parent "$ffm"
%pom_remove_plugin :formatter-maven-plugin "$ffm"
%pom_remove_plugin :impsort-maven-plugin "$ffm" "$ffm/api"
%pom_remove_plugin :maven-javadoc-plugin "$ffm"
%pom_change_dep org.apache.maven:maven-project org.apache.maven:maven-core:any:provided "$ffm/maven-plugin"
%pom_change_dep org.sonatype.sisu:sisu-inject-bean org.eclipse.sisu:org.eclipse.sisu.inject:any:provided "$ffm/maven-plugin"
%pom_change_dep io.smallrye.ffm:smallrye-ffm ::%{ffm_version} net
%pom_add_plugin io.smallrye.ffm:smallrye-ffm-maven-plugin:%{ffm_version} net '
  <executions><execution><goals><goal>transform</goal></goals></execution></executions>'
%pom_xpath_inject pom:project '<properties><maven.compiler.release>22</maven.compiler.release></properties>' net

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
