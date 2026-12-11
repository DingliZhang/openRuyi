# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The legacy suite includes a live network test and exercises pre-JPMS behavior.
%bcond legacy_tests 0

Name:           beanshell
Version:        2.1.0
Release:        %autorelease
Summary:        Java source interpreter and scripting engine
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://beanshell.github.io/
VCS:            git:https://github.com/beanshell/beanshell.git
#!RemoteAsset:  sha256:0b20c57708a7e98c70b400749c7bdf5c028d4e352e4ed0b0750004df793dfa90
Source0:        https://codeload.github.com/beanshell/beanshell/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

%if %{with legacy_tests}
BuildOption(build):  -j
%else
BuildOption(build):  -j -- -Dtest=BshMethodTest,BshSerializationTest,CallStackTest,InterpreterConcurrencyTest,InterpreterTest,PreparsedScriptTest,ReflectTest,StringLiteralTest,VarargsTest
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
Provides:       bundled(objectweb-asm)

%description
BeanShell evaluates Java source code and scripts. This package includes the
BeanShell interpreter, JSR-223 scripting engine, and servlet adapter.

%prep
%autosetup
install -d rpm-src/bsh rpm-resources/META-INF/services
cp -a src/bsh/. rpm-src/bsh/
cp -a engine/src/bsh/. rpm-src/bsh/
find rpm-src -type f ! -name '*.java' -delete
(
    cd src
    find bsh -type f ! -name '*.java' -exec cp --parents -p '{}' ../rpm-resources/ \;
)
install -pm 0644 engine/config/javax.script.ScriptEngineFactory rpm-resources/META-INF/services/
sed -i 's/^bsh.engine./bsh./' rpm-resources/META-INF/services/javax.script.ScriptEngineFactory
install -pm 0644 LICENSE NOTICE rpm-resources/META-INF/

# The release keeps the compiler sources in its Ant layout.
sed -i -e 's@<version>2.0b6</version>@<version>%{version}</version>@' \
    -e '/<properties>/a\    <maven.compiler.release>8</maven.compiler.release>' \
    -e '/<dependencies>/a\    <dependency><groupId>javax.servlet</groupId><artifactId>javax.servlet-api</artifactId><version>4.0.1</version><scope>provided</scope></dependency>' \
    -e '/<\/project>/i\  <build>\n    <sourceDirectory>rpm-src</sourceDirectory>\n    <testSourceDirectory>tests/junitTests/src</testSourceDirectory>\n    <resources><resource><directory>rpm-resources</directory></resource></resources>\n    <plugins>\n      <plugin><artifactId>maven-jar-plugin</artifactId><configuration><archive><manifest><mainClass>bsh.Interpreter</mainClass></manifest></archive></configuration></plugin>\n    </plugins>\n  </build>' \
    pom.xml

%mvn_alias :bsh bsh:bsh org.beanshell:bsh

%check
echo 'print(6 * 7);' > smoke.bsh
java -jar target/bsh-%{version}.jar smoke.bsh > smoke.txt
grep -Fx 42 smoke.txt
jar tf target/bsh-%{version}.jar > jar-contents
grep -Fx bsh/servlet/BshServlet.class jar-contents
grep -Fx META-INF/services/javax.script.ScriptEngineFactory jar-contents
cat > EngineCheck.java <<'JAVA'
import javax.script.ScriptEngineManager;

class EngineCheck {
    public static void main(String[] args) throws Exception {
        var engine = new ScriptEngineManager().getEngineByName("beanshell");
        if (engine == null || !Integer.valueOf(42).equals(engine.eval("6 * 7"))) {
            throw new AssertionError("BeanShell JSR-223 service failed");
        }
    }
}
JAVA
java -cp target/bsh-%{version}.jar EngineCheck.java
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE src/bsh/org/objectweb/asm/LICENSE.txt

%changelog
%autochangelog
