# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           beanshell
Version:        2.1.0
Release:        %autorelease
Summary:        Java source interpreter and scripting engine
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://beanshell.github.io/
VCS:            git:https://github.com/beanshell/beanshell.git
#!RemoteAsset:  sha256:0b20c57708a7e98c70b400749c7bdf5c028d4e352e4ed0b0750004df793dfa90
Source0:        https://github.com/beanshell/beanshell/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

# BeanShell uses a private ASM implementation for its class generator.
Provides:       bundled(objectweb-asm)

%description
BeanShell evaluates Java source code and scripts. The library includes a
JSR-223 scripting engine and the BeanShell interpreter.

%prep
%autosetup
%pom_xpath_set pom:project/pom:version %{version}

%build
install -d target/classes/META-INF/services
# Build the interpreter and JSR-223 engine without the optional servlet adapter.
find src engine/src -type f -name '*.java' ! -path '*/servlet/*' -print | \
    LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find src -type f \( -name '*.bsh' -o -name '*.properties' \) -print0 |
while IFS= read -r -d '' asset; do
    install -Dm 0644 "$asset" "target/classes/${asset#src/}"
done
install -pm 0644 engine/config/javax.script.ScriptEngineFactory target/classes/META-INF/services/
install -pm 0644 LICENSE NOTICE target/classes/META-INF/
install -pm 0644 src/bsh/org/objectweb/asm/LICENSE.txt target/classes/META-INF/ASM-LICENSE.txt
jar --create --file target/bsh.jar --main-class bsh.Interpreter -C target/classes .

%mvn_alias :bsh bsh:bsh org.beanshell:bsh
%mvn_artifact pom.xml target/bsh.jar

%install
%mvn_install

%check
echo 'print("openRuyi");' > smoke.bsh
java -jar target/bsh.jar smoke.bsh > smoke.txt
grep -Fx openRuyi smoke.txt

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE src/bsh/org/objectweb/asm/LICENSE.txt

%changelog
%autochangelog
