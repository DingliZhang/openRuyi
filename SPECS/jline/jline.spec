# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jline
Version:        3.29.0
Release:        %autorelease
Summary:        Java line editing and terminal handling library
License:        BSD-3-Clause
URL:            https://github.com/jline/jline3
VCS:            git:https://github.com/jline/jline3.git
#!RemoteAsset:  sha256:b019ab31d7f94aabc8e12cbf6e39899f44e0b3948bfe66ed1ca69024b76a2b8a
Source0:        https://github.com/jline/jline3/archive/refs/tags/%{name}-%{version}.tar.gz
Source1:        jline.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)

%description
JLine provides line editing, completion, history, and terminal handling for
Java console applications. This package builds the core terminal, reader,
style, native-interface, and input-rc classes needed by the Scala compiler
shell. Optional SSH, telnet, JNA, Jansi, and FFM integrations are not included.

%prep
%autosetup -n jline3-%{name}-%{version}

%build
install -d target/classes
{
    find terminal/src/main/java reader/src/main/java style/src/main/java native/src/main/java \
        -type f -name '*.java' ! -name module-info.java
    for f in InputRC.java Completers.java Styles.java NfaMatcher.java SyntaxHighlighter.java ConsoleOptionGetter.java Source.java; do
        echo "builtins/src/main/java/org/jline/builtins/$f"
    done
} | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 \
    -cp "$(xmvn-resolve com.google.code.findbugs:jsr305)" \
    -d target/classes @target/sources
cp -a terminal/src/main/resources/. target/classes/
install -Dpm 0644 native/src/main/resources/org/jline/nativ/jlinenative.properties \
    target/classes/org/jline/nativ/jlinenative.properties
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: org.jline
Implementation-Version: 3.29.0
MANIFEST
jar --create --file target/jline.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact %{SOURCE1} target/jline.jar
%mvn_alias org.jline:jline org.jline:jline::jdk8:

%install
%mvn_install

%check
jar tf target/jline.jar > target/contents
grep -Fx 'org/jline/reader/LineReader.class' target/contents
grep -Fx 'org/jline/terminal/Terminal.class' target/contents
grep -Fx 'org/jline/builtins/InputRC.class' target/contents
grep -Fx 'org/jline/builtins/Completers.class' target/contents
grep -Fx 'META-INF/services/org/jline/terminal/provider/exec' target/contents
! jar tf target/jline.jar | grep -E 'org/jline/nativ/.+\.(so|dll|jnilib)$'

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
