# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-local-check
Version:        1.0
Release:        %autorelease
Summary:        Test package for offline Maven RPM builds
License:        MulanPSL-2.0
Source0:        pom.xml
Source1:        BuildProbe.java
Source2:        BuildProbeTest.java
Source3:        probe.txt
BuildArch:      noarch
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
Builds a Java library and runs a JUnit test using the system Maven toolchain.

%prep
%setup -c -T
install -pm 0644 %{SOURCE0} pom.xml
install -Dpm 0644 %{SOURCE1} src/main/java/org/openruyi/buildprobe/BuildProbe.java
install -Dpm 0644 %{SOURCE2} src/test/java/org/openruyi/buildprobe/BuildProbeTest.java
install -Dpm 0644 %{SOURCE3} src/main/resources/probe.txt

%build
rpm -q maven-local maven-lib xmvn \
    maven-compiler-plugin maven-resources-plugin maven-jar-plugin maven-surefire-plugin
test -z '%{?jpb_env}'
if rpm -q javapackages-bootstrap >/dev/null 2>&1; then
    echo 'The regular Maven build root must be independent of JPB.'
    exit 1
fi
%mvn_build -j

%install
%mvn_install

%check
test -s target/surefire-reports/TEST-org.openruyi.buildprobe.BuildProbeTest.xml
grep -q 'tests="1"' target/surefire-reports/TEST-org.openruyi.buildprobe.BuildProbeTest.xml
grep -q 'failures="0"' target/surefire-reports/TEST-org.openruyi.buildprobe.BuildProbeTest.xml
jar tf target/maven-local-check-1.0.jar | grep -Fx probe.txt

%files -f .mfiles

%changelog
%autochangelog
