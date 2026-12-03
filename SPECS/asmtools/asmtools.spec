# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 9.1
%global build_number 01
%global source_tag %{upstream_version}-b%{build_number}

Name:           asmtools
Version:        %{upstream_version}~b%{build_number}
Release:        %autorelease
Summary:        Assemblers and disassemblers for Java class files
License:        GPL-2.0-only AND (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://openjdk.org/projects/code-tools/asmtools/
VCS:            git:https://github.com/openjdk/asmtools.git
#!RemoteAsset:  sha256:89ce5b3eb8b1ec9c0df5307c6983771758f71661bb4b86bf65115b417eb6b9a0
Source0:        https://github.com/openjdk/asmtools/archive/refs/tags/%{source_tag}.tar.gz
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  java-devel

Requires:       java-headless

%description
AsmTools provides the Jasm and Jcoder assemblers and their matching Jdis
and Jdec disassemblers. It can create and inspect class files for JVM
regression tests, including class files that javac cannot produce.

%prep
%autosetup -n %{name}-%{source_tag}

%build
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
ant --noconfig -nouserlib -f build/build.xml \
    -DBUILD_DIR="$PWD/build-rpm" -Dbuildprod.tmp.dir="$PWD/build-rpm-tmp" \
    prepare replace-tokens jar

%install
install -Dm0644 build-rpm/binaries/lib/asmtools.jar %{buildroot}%{_datadir}/java/asmtools.jar
install -d %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/asmtools <<'EOF'
#!/bin/sh
exec "${JAVA_HOME:+$JAVA_HOME/bin/}java" -jar '%{_datadir}/java/asmtools.jar' "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/asmtools

%check
asmtools_jar="%{buildroot}%{_datadir}/java/asmtools.jar"
java -jar "$asmtools_jar" -version
mkdir -p check/jasm check/jdis check/jcoder
class_file=org/openjdk/asmtools/source00/Class00.class
java -jar "$asmtools_jar" jasm -d check/jasm docs/Class00.jasm
java -jar "$asmtools_jar" jdis check/jasm/$class_file > check/Class00.jasm
java -jar "$asmtools_jar" jasm -d check/jdis check/Class00.jasm
test -s check/jdis/$class_file
java -jar "$asmtools_jar" jdec check/jasm/$class_file > check/Class00.jcod
java -jar "$asmtools_jar" jcoder -d check/jcoder check/Class00.jcod
cmp check/jasm/$class_file check/jcoder/$class_file

%files
%license LICENSE
%doc README.html README.md docs/UsingTools.md docs/jasm.md
%{_bindir}/asmtools
%{_datadir}/java/asmtools.jar

%changelog
%autochangelog
