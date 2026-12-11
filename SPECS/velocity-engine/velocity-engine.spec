# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           velocity-engine
Version:        2.4.1
Release:        %autorelease
Summary:        Apache Velocity template engine and scripting support
License:        Apache-2.0
URL:            https://velocity.apache.org/engine/
VCS:            git:https://github.com/apache/velocity-engine.git
#!RemoteAsset:  sha256:108aa00adc92d24ba88fc02f53183ca3b191791ebf5dc4d0ed96b585c9bc4a99
Source0:        https://codeload.github.com/apache/velocity-engine/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
Source1:        BundleManifest.java
# Generate the parser and bundle manifest with the distribution toolchain.
Patch2000:      2000-build-velocity-engine-offline.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -pl :velocity-engine-core,:velocity-engine-scripting -am -Dmaven.compiler.release=8 -Duser.timezone=Europe/Paris
BuildRequires:  javacc
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.velocity:velocity-master:pom:7)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
Apache Velocity evaluates text templates against Java objects. The package
provides the template engine, its standard grammar, and the JSR 223 scripting
engine.

%prep
%autosetup -p1
pushd velocity-engine-core
install -d target/parser
sed -e 's/${parser.package}/org.apache.velocity.runtime.parser/g' \
    -e 's/${parser.basename}/Standard/g' \
    -e 's/${parser.char.asterisk}/*/g' -e 's/${parser.char.at}/@/g' \
    -e 's/${parser.char.dollar}/$/g' -e 's/${parser.char.hash}/#/g' \
    src/main/parser/Parser.jjt > target/parser/Parser.jjt
jjtree -OUTPUT_DIRECTORY=target/parser -MULTI=true -BUILD_NODE_FILES=false \
    -NODE_USES_PARSER=true -NODE_PACKAGE=org.apache.velocity.runtime.parser.node target/parser/Parser.jjt
javacc -OUTPUT_DIRECTORY=target/parser -STATIC=false -TOKEN_MANAGER_USES_PARSER=true target/parser/Parser.jj
rm target/parser/{CharStream,Node,ParseException}.java
for source in target/parser/*.java; do
    package=$(sed -n "s/^[[:space:]]*package \([^;]*\);.*/\1/p" "$source")
    install -Dpm 0644 "$source" "src/main/java/${package//.//}/${source##*/}"
done
sed 's/${project.version}/%{version}/g' src/main/java-templates/org/apache/velocity/runtime/VelocityEngineVersion.java \
    > src/main/java/org/apache/velocity/runtime/VelocityEngineVersion.java
popd

for module in velocity-engine-core velocity-engine-scripting; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

%build -a
# Bndlib supplies the OSGi metadata while the Bundle Plugin is built with Velocity.
bnd_path=$(find %{_javadir}/aqute-bndlib %{_javadir}/osgi-* %{_javadir}/slf4j -name '*.jar' | sort | paste -sd :)
engine_classpath=$(xmvn-resolve -c org.apache.commons:commons-lang3 org.slf4j:slf4j-api)
for component in core scripting; do
    module="velocity-engine-$component"
    archive="$module/target/$module-%{version}.jar"
    java --class-path "$bnd_path" %{SOURCE1} "$archive" "$component" %{version} \
        "$engine_classpath:velocity-engine-core/target/velocity-engine-core-%{version}.jar" \
        > "$module/target/osgi.mf"
    sed -i '/^Manifest-Version:/d' "$module/target/osgi.mf"
    jar --update --file "$archive" --manifest "$module/target/osgi.mf"
done

%check
jar tf velocity-engine-core/target/velocity-engine-core-%{version}.jar > archive-entries
grep -Fx 'org/apache/velocity/runtime/parser/StandardParser.class' archive-entries
grep -Fx 'org/apache/velocity/runtime/parser/Parser.jjt' archive-entries
jar tf velocity-engine-scripting/target/velocity-engine-scripting-%{version}.jar > archive-entries
grep -Fx 'META-INF/services/javax.script.ScriptEngineFactory' archive-entries

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
