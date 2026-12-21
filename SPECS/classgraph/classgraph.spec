# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           classgraph
Version:        6.0.3
Release:        %autorelease
Summary:        Classpath and Java module path scanner
License:        MIT
URL:            https://github.com/classgraph/classgraph
VCS:            git:https://github.com/classgraph/classgraph.git
#!RemoteAsset:  sha256:7b97c31b17d6bf21cd5f0449c0d6dacc31c7af0e235681cf1a686e4f0ed0431b
Source0:        https://codeload.github.com/classgraph/classgraph/tar.gz/refs/tags/classgraph-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
ClassGraph inspects class files and resources on the classpath and
module path without loading the classes themselves.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The optional reflection drivers are resolved by name at runtime.
# A manifest identifies this library to the Java module system.
printf 'Automatic-Module-Name: io.github.classgraph\n' > manifest

%build
mkdir classes
find src/main/java -name '*.java' | sort > sources
javac -encoding UTF-8 --release 8 -d classes @sources
jar cfm %{name}.jar manifest -C classes .
%mvn_artifact pom.xml %{name}.jar

%install
%mvn_install
%files -f .mfiles
%doc README.md
%license LICENSE-ClassGraph.txt

%changelog
%autochangelog
