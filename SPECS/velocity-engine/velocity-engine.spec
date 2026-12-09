# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           velocity-engine
Version:        2.4.1
Release:        %autorelease
Summary:        Apache Velocity template engine for Java
License:        Apache-2.0
URL:            https://velocity.apache.org/engine/
VCS:            git:https://github.com/apache/velocity-engine.git
#!RemoteAsset:  sha256:108aa00adc92d24ba88fc02f53183ca3b191791ebf5dc4d0ed96b585c9bc4a99
Source0:        https://github.com/apache/velocity-engine/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  javacc
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Velocity renders text templates from Java objects. It is used by
Maven resource processing and reporting plugins.

%prep
%autosetup

%pom_remove_parent velocity-engine-core
%pom_xpath_inject pom:project '<groupId>org.apache.velocity</groupId><version>%{version}</version>' velocity-engine-core
%pom_xpath_remove "pom:dependency[pom:scope='test']" velocity-engine-core
%pom_change_dep :slf4j-api org.slf4j:slf4j-api:1.7.36 velocity-engine-core
%pom_xpath_remove "pom:project/pom:build|pom:project/pom:profiles" velocity-engine-core

%build
pushd velocity-engine-core
compile_path="$(xmvn-resolve org.apache.commons:commons-lang3):$(xmvn-resolve org.slf4j:slf4j-api)"
install -d target/parser target/classes/META-INF

# Substitute the standard parser settings from velocity-engine-core/pom.xml.
sed -e 's/${parser.package}/org.apache.velocity.runtime.parser/g' \
    -e 's/${parser.basename}/Standard/g' \
    -e 's/${parser.char.asterisk}/*/g' -e 's/${parser.char.at}/@/g' \
    -e 's/${parser.char.dollar}/$/g' -e 's/${parser.char.hash}/#/g' \
    src/main/parser/Parser.jjt > target/parser/Parser.jjt
jjtree -OUTPUT_DIRECTORY=target/parser -MULTI=true -BUILD_NODE_FILES=false \
    -NODE_USES_PARSER=true -NODE_PACKAGE=org.apache.velocity.runtime.parser.node target/parser/Parser.jjt
javacc -OUTPUT_DIRECTORY=target/parser -STATIC=false -TOKEN_MANAGER_USES_PARSER=true target/parser/Parser.jj

# Use the upstream Velocity versions of these parser interfaces and classes.
rm target/parser/{CharStream,Node,ParseException}.java
sed 's/${project.version}/%{version}/g' src/main/java-templates/org/apache/velocity/runtime/VelocityEngineVersion.java \
    > target/parser/VelocityEngineVersion.java

find src/main/java target/parser -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$compile_path" -d target/classes @target/sources
cp -a src/main/resources/. target/classes/
install -pm 0644 ../LICENSE ../NOTICE target/classes/META-INF/
install -pm 0644 src/main/parser/Parser.jjt target/classes/org/apache/velocity/runtime/parser/
jar --create --file target/velocity-engine-core.jar -C target/classes .
popd
%mvn_artifact velocity-engine-core/pom.xml velocity-engine-core/target/velocity-engine-core.jar

%install
%mvn_install

%check
compile_path="$(xmvn-resolve org.apache.commons:commons-lang3):$(xmvn-resolve org.slf4j:slf4j-api)"
cat > Render.java <<'JAVA'
import java.io.StringWriter;
import org.apache.velocity.VelocityContext;
import org.apache.velocity.app.VelocityEngine;

class Render {
    public static void main(String[] args) {
        var context = new VelocityContext();
        context.put("name", "openRuyi");
        var output = new StringWriter();
        new VelocityEngine().evaluate(context, output, "smoke", "Hello, $name!");
        if (!output.toString().equals("Hello, openRuyi!")) {
            throw new AssertionError(output.toString());
        }
    }
}
JAVA
java -cp "$compile_path:velocity-engine-core/target/velocity-engine-core.jar" Render.java

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
