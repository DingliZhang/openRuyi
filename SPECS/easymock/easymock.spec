# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           easymock
Version:        5.7.0
Release:        %autorelease
Summary:        Mock objects for Java classes and interfaces
License:        Apache-2.0
URL:            https://easymock.org/
VCS:            git:https://github.com/easymock/easymock.git
#!RemoteAsset:  sha256:323603483db8574eeda542c19e8257562e185be31d7f3454b4770d0bd2fca8b6
Source0:        https://codeload.github.com/easymock/easymock/tar.gz/refs/tags/easymock-%{version}#/%{name}-%{version}.tar.gz
Source1:        BundleManifest.java
Source2:        NOTICE
# Use the distribution Maven and test toolchain.
Patch2000:      2000-build-and-test-easymock-offline.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -pl :easymock,:easymock-test-junit5,:easymock-test-nodeps,:easymock-test-testng,:easymock-test-java8 -am -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy) = 1.18.12
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng) = 3.2.2
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.droidparts.dexmaker:dexmaker) = 1.5
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.objenesis:objenesis:3.6)
BuildRequires:  mvn(org.ow2.asm:asm:9.10.1)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.testng:testng) = 7.12.0

%description
EasyMock creates mock objects for Java interfaces and classes. It provides
record and replay verification, proxy generation, annotation-based injection,
and JUnit and TestNG test integrations.

%prep
%autosetup -N -n %{name}-%{name}-%{version}
find . -name pom.xml -exec sed -i 's/\r$//' {} +
%autopatch -p1
find . -name pom.xml -exec sed -i 's/${revision}/%{version}/g' {} +
install -Dpm 0644 core/LICENSE.txt core/src/main/resources/META-INF/LICENSE
install -Dpm 0644 %{SOURCE2} core/src/main/resources/META-INF/NOTICE
%mvn_package ':easymock-test-*' __noinstall

%build -a
bnd_path=$(find %{_javadir}/aqute-bndlib %{_javadir}/osgi-* %{_javadir}/slf4j -name '*.jar' | sort | paste -sd :)
dependencies=$(xmvn-resolve -c net.bytebuddy:byte-buddy:1.18.12 org.objenesis:objenesis:3.6 org.ow2.asm:asm:9.10.1)
archive=core/target/easymock-%{version}.jar
java --class-path "$bnd_path" %{SOURCE1} "$archive" %{version} "$dependencies" > core/target/osgi.mf
sed -i '/^Manifest-Version:/d' core/target/osgi.mf
jar --update --file "$archive" --manifest core/target/osgi.mf

%check
jar tf core/target/easymock-%{version}.jar > archive-entries
grep -Fx 'org/easymock/internal/AndroidClassProxyFactory.class' archive-entries
grep -Fx 'org/easymock/internal/ClassProxyFactory.class' archive-entries
grep -Fx 'org/easymock/EasyMockExtension.class' archive-entries
grep -Fx 'org/easymock/EasyMockListener.class' archive-entries
grep -Fx 'org/easymock/EasyMockRule.class' archive-entries
grep -Fx 'org/easymock/EasyMockRunner.class' archive-entries
jar --describe-module --file core/target/easymock-%{version}.jar | grep -F 'org.easymock'

%files -f .mfiles
%doc README.md ReleaseNotes.md
%license core/LICENSE.txt core/src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
