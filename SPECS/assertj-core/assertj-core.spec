# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           assertj-core
Version:        3.24.2
Release:        %autorelease
Summary:        Fluent assertions for Java tests
License:        Apache-2.0
URL:            https://assertj.github.io/doc/
VCS:            git:https://github.com/assertj/assertj.git
#!RemoteAsset:  sha256:72c24aecb84c355cf30ee98a0115c8a5a732633f4f7cecd39b5248a1812a2c7a
Source0:        https://github.com/assertj/assertj/archive/refs/tags/assertj-build-%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        assertj-core.mf
Source2:        assertj-guava.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Djunit-jupiter.version=5.14.2

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.opentest4j:opentest4j)

%description
AssertJ provides strongly typed assertions for Java tests. This package
includes the core and Guava modules and the release BOM and parent POMs.

%prep
%autosetup -n assertj-assertj-build-%{version}

# The separate integration reactor requires external OSGi and test tooling.
%pom_disable_module assertj-tests
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :nexus-staging-maven-plugin
%pom_remove_plugin -r :license-maven-plugin
%pom_remove_plugin -r :spotbugs-maven-plugin
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin :flatten-maven-plugin assertj-bom
%pom_remove_plugin -r :yuicompressor-maven-plugin
%pom_remove_plugin -r biz.aQute.bnd:

# Mockito needs AssertJ for its tests. Keep the Guava tests in the reactor.
%pom_remove_dep org.mockito:mockito-bom assertj-parent
%pom_xpath_remove 'pom:project/pom:dependencies/pom:dependency[pom:scope="test"]' assertj-core
%pom_xpath_inject pom:project/pom:properties '<maven.test.skip>true</maven.test.skip>' assertj-core

cp -p %{SOURCE1} assertj-core/bundle.mf
cp -p %{SOURCE2} assertj-guava/bundle.mf
for module in assertj-core assertj-guava; do
    %pom_add_plugin :maven-jar-plugin "$module" '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
    install -Dpm 0644 LICENSE.txt "$module/src/main/resources/META-INF/LICENSE.txt"
done

%build -a
# The Java 9 descriptor is in the multi-release layer; the base classes use Java 8.
sed -i 's#<requiresJava>9</requiresJava>#<requiresJava>8</requiresJava>#' .xmvn-reactor

%check
jar tf assertj-core/target/assertj-core-%{version}.jar > assertj-core/target/jar-contents
grep -Fx org/assertj/core/api/Assertions.class assertj-core/target/jar-contents
grep -Fx META-INF/versions/9/module-info.class assertj-core/target/jar-contents
jar tf assertj-guava/target/assertj-guava-%{version}.jar \
    | grep -Fx org/assertj/guava/api/Assertions.class

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
