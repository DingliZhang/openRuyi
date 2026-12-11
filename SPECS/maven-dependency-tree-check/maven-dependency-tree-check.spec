# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-dependency-tree-check
Version:        1.0
Release:        %autorelease
Summary:        Offline consumer check for the packaged Maven Dependency Tree
License:        MulanPSL-2.0
URL:            https://openruyi.cn/
Source0:        pom.xml
Source1:        DependencyTreeTest.java
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
Compiles and runs an independent consumer of the installed Maven
Dependency Tree and Maven Resolver RPMs.

%prep
%setup -c -T
install -pm 0644 %{SOURCE0} pom.xml
install -Dpm 0644 %{SOURCE1} src/test/java/org/openruyi/check/DependencyTreeTest.java

%check
test -f target/surefire-reports/TEST-org.openruyi.check.DependencyTreeTest.xml
grep -F 'tests="1"' target/surefire-reports/TEST-org.openruyi.check.DependencyTreeTest.xml
grep -F 'failures="0"' target/surefire-reports/TEST-org.openruyi.check.DependencyTreeTest.xml

%files -f .mfiles
%doc src/test/java/org/openruyi/check/DependencyTreeTest.java

%changelog
%autochangelog
