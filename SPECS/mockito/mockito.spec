# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mockito
Version:        4.11.0
Release:        %autorelease
Summary:        Mock object library for Java tests
License:        MIT
URL:            https://site.mockito.org/
VCS:            git:https://github.com/mockito/mockito.git
#!RemoteAsset:  sha256:0c17a6016fb7cda11a42e3f938beb8f1bc7448fcc9f9d3f7c70d93f79e4d3a55
Source0:        https://github.com/mockito/mockito/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:2bc2e3c8c8b313fdac231f23822225b07831dc899d067072f49d5f8ae37e739a
Source1:        https://maven.aliyun.com/repository/central/org/mockito/mockito-core/%{version}/mockito-core-%{version}.pom
#!RemoteAsset:  sha256:83e63e9c1c688ad0522146b4aa77948c9973ac01829e10336462369561a80344
Source2:        https://maven.aliyun.com/repository/central/org/mockito/mockito-inline/%{version}/mockito-inline-%{version}.pom
#!RemoteAsset:  sha256:3553b459f032f377365d19e448a03ba9774c79ec050b0f307d1b896c5759f142
Source3:        https://maven.aliyun.com/repository/central/org/mockito/mockito-proxy/%{version}/mockito-proxy-%{version}.pom
#!RemoteAsset:  sha256:e6fa6b8e798d398dc9c0442041aa341e781baba4c86bfc76181ee84d77c15bba
Source4:        https://maven.aliyun.com/repository/central/org/mockito/mockito-subclass/%{version}/mockito-subclass-%{version}.pom
#!RemoteAsset:  sha256:b724ad13e3e450cb022672fe5ca6f1d38d5d7485246a3ff3d278edf9321e3417
Source5:        https://maven.aliyun.com/repository/central/org/mockito/mockito-junit-jupiter/%{version}/mockito-junit-jupiter-%{version}.pom
#!RemoteAsset:  sha256:d8531a746c988f7f68ed5f188cdea945006aea993ec5df9e524e0d27d61491da
Source6:        https://maven.aliyun.com/repository/central/org/mockito/mockito-bom/%{version}/mockito-bom-%{version}.pom
Source7:        mockito-reactor.pom
Source8:        mockito-dispatcher.xml
Source9:        mockito-core.mf
Source10:       mockito-junit-jupiter.mf
Patch0:         2000-accept-jdk25-abstract-instantiation-failure.patch
# https://github.com/mockito/mockito/commit/82998ff78a14b2111e07ba24c5a7fa731a5f0a82
Patch1:         2001-select-the-mock-maker-that-created-the-handler.patch
Patch2:         2002-synchronize-stubbing-snapshots.patch
Patch3:         2003-isolate-the-junit-rule-and-stack-location-tests.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.objenesis:objenesis:3.6)
BuildRequires:  mvn(org.opentest4j:opentest4j)
BuildRequires:  unzip

%description
Mockito provides mock objects and stubbing and verification APIs for Java tests.

%package inline
Summary:        Inline Mockito mock maker

%description inline
This artifact selects the inline mock maker for final classes and methods.

%package proxy
Summary:        Java proxy Mockito mock maker

%description proxy
This artifact selects the Java proxy mock maker for interfaces.

%package subclass
Summary:        Subclass Mockito mock maker

%description subclass
This artifact selects the subclass mock maker.

%package junit-jupiter
Summary:        Mockito extension for JUnit Jupiter

%description junit-jupiter
This module initializes annotated mocks and manages Mockito sessions in JUnit Jupiter tests.

%package bom
Summary:        Mockito bill of materials

%description bom
The Maven bill of materials manages versions of the Mockito release artifacts.

%prep
%autosetup -n mockito-%{version} -p1

# Build the Linux JVM modules from the Gradle source release with local Maven.
mkdir core installed-poms
mv src core/
sed 's/@VERSION@/%{version}/g' %{SOURCE7} > pom.xml
cp -p %{SOURCE1} core/pom.xml
cp -p %{SOURCE2} subprojects/inline/pom.xml
cp -p %{SOURCE3} subprojects/proxy/pom.xml
cp -p %{SOURCE4} subprojects/subclass/pom.xml
cp -p %{SOURCE5} subprojects/junit-jupiter/pom.xml
cp -p %{SOURCE6} subprojects/bom/pom.xml
%pom_change_dep net.bytebuddy:byte-buddy net.bytebuddy:byte-buddy:1.18.12:compile core
%pom_change_dep net.bytebuddy:byte-buddy-agent net.bytebuddy:byte-buddy-agent:1.18.12:compile core
%pom_change_dep org.objenesis:objenesis org.objenesis:objenesis:3.6:runtime core
%pom_change_dep org.junit.jupiter:junit-jupiter-api org.junit.jupiter:junit-jupiter-api:5.14.2:runtime subprojects/junit-jupiter

# Preserve the published runtime scopes, and add the compile and test edges
# that are local to the source build.
for module in core subprojects/{inline,proxy,subclass,junit-jupiter,bom}; do
    cp -p "$module/pom.xml" "installed-poms/${module##*/}.pom"
    relative_parent=../../pom.xml
    if [ "$module" = core ]; then
        relative_parent=../pom.xml
    fi
    %pom_xpath_inject pom:project "<parent><groupId>org.openruyi.packaging</groupId><artifactId>mockito-reactor</artifactId><version>%{version}</version><relativePath>$relative_parent</relativePath></parent>" "$module"
done
%pom_change_dep org.objenesis:objenesis org.objenesis:objenesis:3.6:compile core
%pom_add_dep junit:junit:4.13.2:provided core
%pom_add_dep org.hamcrest:hamcrest-core:3.0:provided core
%pom_add_dep org.opentest4j:opentest4j:1.3.0:provided core
# The core suite exercises copying the private fields of boxed arguments.
%pom_xpath_inject pom:project '<properties><mockito.test.jvm.args>--add-opens=java.base/java.lang=ALL-UNNAMED</mockito.test.jvm.args></properties>' core
%pom_change_dep org.junit.jupiter:junit-jupiter-api org.junit.jupiter:junit-jupiter-api:5.14.2:compile subprojects/junit-jupiter
%pom_change_dep org.mockito:mockito-core org.mockito:mockito-core:%{version}:compile subprojects/proxy
for module in core subprojects/{inline,proxy,subclass,junit-jupiter}; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/LICENSE"
    %pom_add_dep org.assertj:assertj-core:3.24.2:test "$module"
done
for module in inline proxy subclass; do
    %pom_add_dep junit:junit:4.13.2:test "subprojects/$module"
    %pom_add_dep org.hamcrest:hamcrest-core:3.0:test "subprojects/$module"
done
%pom_add_dep org.junit.jupiter:junit-jupiter-engine:5.14.2:test subprojects/junit-jupiter
%pom_add_dep org.junit.platform:junit-platform-launcher:1.14.2:test subprojects/junit-jupiter

# The inline maker loads its dispatcher into the bootstrap class loader.
%pom_add_plugin :maven-antrun-plugin:3.1.0 core "$(cat %{SOURCE8})"
cp -p %{SOURCE9} core/bundle.mf
cp -p %{SOURCE10} subprojects/junit-jupiter/bundle.mf
%pom_add_plugin :maven-jar-plugin core '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive><excludes><exclude>**/inject/MockMethodDispatcher.class</exclude><exclude>**/inject/package-info.class</exclude></excludes></configuration>'
%pom_add_plugin :maven-jar-plugin subprojects/junit-jupiter '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%mvn_package :mockito-reactor __noinstall
%mvn_package :mockito-inline inline
%mvn_package :mockito-proxy proxy
%mvn_package :mockito-subclass subclass
%mvn_package :mockito-junit-jupiter junit-jupiter
%mvn_package :mockito-bom bom

%build -a
rm -f .xmvn-reactor
%mvn_artifact -Dtype=pom installed-poms/bom.pom
%mvn_artifact -DrequiresJava=8 installed-poms/core.pom core/target/mockito-core-%{version}.jar
for module in inline proxy subclass junit-jupiter; do
    %mvn_artifact -DrequiresJava=8 "installed-poms/$module.pom" "subprojects/$module/target/mockito-$module-%{version}.jar"
done

%check
jar tf core/target/mockito-core-%{version}.jar > core/target/jar-contents
grep -Fx org/mockito/Mockito.class core/target/jar-contents
grep -Fx org/mockito/internal/creation/bytebuddy/inject/MockMethodDispatcher.raw core/target/jar-contents
if grep -Fx org/mockito/internal/creation/bytebuddy/inject/MockMethodDispatcher.class core/target/jar-contents; then
    exit 1
fi
for module in inline proxy subclass; do
    unzip -p "subprojects/$module/target/mockito-$module-%{version}.jar" mockito-extensions/org.mockito.plugins.MockMaker
done
jar tf subprojects/junit-jupiter/target/mockito-junit-jupiter-%{version}.jar \
    | grep -Fx org/mockito/junit/jupiter/MockitoExtension.class

%files -f .mfiles
%doc README.md
%license LICENSE

%files inline -f .mfiles-inline
%license LICENSE

%files proxy -f .mfiles-proxy
%license LICENSE

%files subclass -f .mfiles-subclass
%license LICENSE

%files junit-jupiter -f .mfiles-junit-jupiter
%license LICENSE

%files bom -f .mfiles-bom
%license LICENSE

%changelog
%autochangelog
