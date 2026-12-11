# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-local-commons-text-check
Version:        1.0
Release:        %autorelease
Summary:        Offline RPM consumer of Apache Commons Text
License:        MulanPSL-2.0
Source0:        pom.xml
Source1:        CommonsTextProbe.java
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-text) >= 1.14.0

%description
Compiles and runs a Java program that resolves Commons Text and its Commons
Lang dependency from the RPM Maven repository.

%prep
%setup -c -T
install -pm 0644 %{SOURCE0} pom.xml
install -Dpm 0644 %{SOURCE1} src/main/java/org/openruyi/buildprobe/CommonsTextProbe.java

%build -p
if rpm -q --quiet javapackages-bootstrap; then
    exit 1
fi
rpm -qf "$(xmvn-resolve org.apache.commons:commons-text)"
rpm -qf "$(xmvn-resolve org.apache.commons:commons-lang3)"

%check
commons_text="$(xmvn-resolve org.apache.commons:commons-text)"
commons_lang="$(xmvn-resolve org.apache.commons:commons-lang3)"
java -cp "target/%{name}-%{version}.jar:$commons_text:$commons_lang" \
    org.openruyi.buildprobe.CommonsTextProbe

%files -f .mfiles

%changelog
%autochangelog
