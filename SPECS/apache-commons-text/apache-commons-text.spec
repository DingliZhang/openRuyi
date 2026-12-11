# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-text
Version:        1.14.0
Release:        %autorelease
Summary:        Java algorithms for working with text
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-text/
VCS:            git:https://github.com/apache/commons-text.git
#!RemoteAsset:  sha256:8a95feefae657229e09c19a09ce3d11138bb4e929431f2d8cbb9ab9ff02fec17
Source0:        https://archive.apache.org/dist/commons/text/source/commons-text-%{version}-src.tar.gz
Source1:        EscapeXml.java
BuildArch:      noarch
BuildSystem:    maven

# Restore the upstream suite once Commons Parent, Jupiter, Commons RNG,
# Byte Buddy, JMH, and the Java 25 scripting test dependencies are built.
BuildOption(build):  -j -f
BuildOption(build):  -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=ISO-8859-1
BuildRequires:  glibc
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3) >= 3.18.0

%description
Apache Commons Text provides algorithms for manipulating text, including
escaping, interpolation, and string similarity.

%prep
%autosetup -n commons-text-%{version}-src
iconv -f ISO-8859-1 -t UTF-8 RELEASE-NOTES.txt > RELEASE-NOTES.utf8
mv RELEASE-NOTES.utf8 RELEASE-NOTES.txt
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -pm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

# Expand the inherited coordinates while the parent and test stack are built.
%pom_remove_parent
%pom_xpath_inject 'pom:project' '<groupId>org.apache.commons</groupId>'
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:project/pom:profiles/pom:profile[starts-with(pom:id, 'java-')]"
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"

%check
commons_lang=$(xmvn-resolve org.apache.commons:commons-lang3)
java -cp "target/commons-text-%{version}.jar:$commons_lang" %{SOURCE1}

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
