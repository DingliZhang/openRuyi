# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javacc
Version:        7.0.13
Release:        %autorelease
Summary:        Java parser and lexical analyzer generator
License:        BSD-3-Clause
URL:            https://javacc.github.io/javacc/
VCS:            git:https://github.com/javacc/javacc.git
#!RemoteAsset:  sha256:d1bfebb4ca9261c5c3b16b00280b3278a41b193ca8503f2987f72de453bf99c6
Source0:        https://github.com/javacc/javacc/archive/refs/tags/javacc-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local

Requires:       java-headless

%description
JavaCC generates Java parsers and lexical analyzers from grammar files.
The library also includes JJTree, which adds syntax tree generation.

%prep
%autosetup -n javacc-javacc-%{version}
find bootstrap lib -type f -name '*.jar' -delete

%build
# JavaCC uses an existing generator to regenerate its own parser.
export JAVA_HOME=%{java_home}
/usr/bin/ant -Dbootstrap-jar=%{_datadir}/javapackages-bootstrap/javacc.jar jar
%mvn_file :javacc javacc/javacc
%mvn_artifact pom.xml target/javacc.jar

%install
%mvn_install

install -dm 0755 %{buildroot}%{_bindir}
for command in javacc jjtree; do
    cat > "%{buildroot}%{_bindir}/$command" <<SH
#!/bin/sh
java_cmd=java
if [ -n "\${JAVA_HOME:-}" ]; then
    java_cmd="\$JAVA_HOME/bin/java"
fi
exec "\$java_cmd" -cp %{_javadir}/javacc/javacc.jar "$command" "\$@"
SH
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
test "$(java -cp target/javacc.jar javacc -version)" = "%{version}"

%files -f .mfiles
%doc README.md
%license LICENSE
%{_bindir}/javacc
%{_bindir}/jjtree

%changelog
%autochangelog
