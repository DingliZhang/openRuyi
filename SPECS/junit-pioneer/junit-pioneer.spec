# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit-pioneer
Version:        1.9.1
Release:        %autorelease
Summary:        JUnit Jupiter extensions for parameterized tests and test resources
License:        EPL-2.0
URL:            https://junit-pioneer.org/
VCS:            git:https://github.com/junit-pioneer/junit-pioneer.git
#!RemoteAsset:  sha256:ad48e978a582f804b132bce4212c047a05f6479df985b1578f59a611070479ae
Source0:        https://codeload.github.com/junit-pioneer/junit-pioneer/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:1fdd29939e8cbe88de54c549c264c7dedf21fc2295b67c3cabd6ac546f5238ba
Source1:        https://maven.aliyun.com/repository/central/org/junit-pioneer/%{name}/%{version}/%{name}-%{version}.pom
Patch0:         junit-pioneer-extension-context.patch
Patch1:         junit-pioneer-arguments.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dmaven.compiler.testRelease=11 -Dproject.build.sourceEncoding=UTF-8 -Djvm=%{_jvmdir}/java-17-openjdk/bin/java

BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.jimfs:jimfs)
BuildRequires:  mvn(nl.jqno.equalsverifier:equalsverifier)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-commons)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.platform:junit-platform-testkit)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
JUnit Pioneer extends JUnit Jupiter with test argument sources, system
property and environment controls, retries and test resource management.

%prep
%autosetup -p1
cp -p %{SOURCE1} pom.xml
sed -i 's@build/resources/test/@target/test-classes/@g' \
    src/test/java/org/junitpioneer/jupiter/json/JsonFileSourceArgumentsProviderTests.java
sed -i 's/at least one set of arguments for this/at least one arguments source for this/' \
    src/test/java/org/junitpioneer/jupiter/cartesian/CartesianTestExtensionTests.java
sed -i 's/argument array must not be null/arguments array must not be null/' \
    src/test/java/org/junitpioneer/jupiter/CartesianProductTestExtensionTests.java
# JUnit closes AutoCloseable entries remaining in the extension store.
# Return ownership of the process streams when restoring them in afterEach.
sed -i 's/\.get(SYSTEM_/.remove(SYSTEM_/g' \
    src/main/java/org/junitpioneer/jupiter/StdIoExtension.java

# The published Gradle POM maps implementation dependencies to runtime.
# Put the three JUnit libraries on the compile path and use system versions.
%pom_remove_dep org.junit:junit-bom
%pom_change_dep :junit-jupiter-api org.junit.jupiter:junit-jupiter-api:any:compile
%pom_change_dep :junit-jupiter-params org.junit.jupiter:junit-jupiter-params:any:compile
%pom_change_dep :junit-platform-launcher org.junit.platform:junit-platform-launcher:any:compile
%pom_add_dep org.junit.jupiter:junit-jupiter-engine::test
%pom_add_dep org.junit.platform:junit-platform-testkit::test
%pom_add_dep org.assertj:assertj-core::test
%pom_add_dep org.mockito:mockito-core::test
%pom_add_dep com.google.jimfs:jimfs::test
%pom_add_dep nl.jqno.equalsverifier:equalsverifier::test

# EnvironmentVariableUtilsTests install a SecurityManager on JDK 17.
%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <argLine>-XX:ActiveProcessorCount=4 -Djava.security.manager=allow --add-opens=java.base/java.util=ALL-UNNAMED --add-opens=java.base/java.lang=ALL-UNNAMED</argLine>
  </configuration>'

%build -a
modules=$(build-classpath junit5/junit-jupiter-api junit5/junit-jupiter-params \
    junit5/junit-platform-commons junit5/junit-platform-launcher \
    jackson-core/jackson-core jackson-databind/jackson-databind jackson-annotations/jackson-annotations)
javac --release 9 --module-path "$modules" --patch-module org.junitpioneer=target/classes \
    -d target/module src/main/module/module-info.java
jar --update --file target/%{name}-%{version}.jar -C target/module module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
