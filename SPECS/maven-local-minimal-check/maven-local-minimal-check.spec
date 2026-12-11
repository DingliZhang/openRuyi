# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-local-minimal-check
Version:        1.0
Release:        %autorelease
Summary:        Offline Maven RPM build probe
License:        MulanPSL-2.0
Source0:        pom.xml
Source1:        BuildProbe.java
Source2:        probe.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -- -Dopenruyi.buildsystem.probe=true
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)

%description
Builds and runs a Java program using a Maven dependency from the RPM repository.

%prep
%setup -c -T
install -pm 0644 %{SOURCE0} pom.xml
install -Dpm 0644 %{SOURCE1} src/main/java/org/openruyi/buildprobe/BuildProbe.java
install -Dpm 0644 %{SOURCE2} src/main/resources/probe.txt

%build -p
rpm -q maven-local maven-lib xmvn apache-commons-lang3
test -z '%{?jpb_env}'
if rpm -q --quiet javapackages-bootstrap; then
    echo 'Unexpected javapackages-bootstrap in the Maven build root'
    exit 1
fi

%install -a
test -f .mfiles

%check
java -cp 'target/%{name}-%{version}.jar:%{_javadir}/apache-commons-lang3/commons-lang3.jar' \
    org.openruyi.buildprobe.BuildProbe

%files -f .mfiles

%changelog
%autochangelog
