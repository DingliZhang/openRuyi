# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-collections4
Version:        4.4
Release:        %autorelease
Summary:        Extensions to the Java Collections Framework
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
VCS:            git:https://github.com/apache/commons-collections.git
#!RemoteAsset:  sha256:2af935fa71a47c3bcd43ae8fb49526ca2035ae027bfeb758d16fee2d8b010a60
Source0:        https://archive.apache.org/dist/commons/collections/source/%{name}-%{version}-src.tar.gz
Source1:        BundleManifest.java
# Build and test with the distribution toolchain.
Patch2000:      2000-use-distribution-maven-and-test-libraries.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.easymock:easymock)

%description
Apache Commons Collections provides collection types, iterators, adapters,
functors, bidirectional maps, bags and other extensions to the standard Java
Collections Framework.

%package tests
Summary:        Test framework for Commons Collections 4
Requires:       %{name} = %{version}-%{release}

%description tests
The test framework and fixtures used by Commons Collections 4.

%prep
%autosetup -N -n %{name}-%{version}-src
sed -i 's/\r$//' pom.xml
%autopatch -p1
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt
%mvn_package :%{name}:jar:tests: tests

%build -a
bnd_path=$(find %{_javadir}/aqute-bndlib %{_javadir}/osgi-* %{_javadir}/slf4j -name '*.jar' | sort | paste -sd :)
java --class-path "$bnd_path" %{SOURCE1} target/%{name}-%{version}.jar %{version} > target/osgi.mf
sed -i '/^Manifest-Version:/d' target/osgi.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/osgi.mf

%check
jar --describe-module --file target/%{name}-%{version}.jar | grep -F 'org.apache.commons.collections4'
jar tf target/%{name}-%{version}-tests.jar | grep -Fx 'org/apache/commons/collections4/BulkTest.class'

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%files tests -f .mfiles-tests
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
