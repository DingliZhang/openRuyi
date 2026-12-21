# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           velocity-engine
Version:        2.5
Release:        %autorelease
Summary:        Apache Velocity template engine and scripting support
License:        Apache-2.0
URL:            https://velocity.apache.org/engine/
VCS:            git:https://github.com/apache/velocity-engine.git
#!RemoteAsset:  sha256:9905d5b552bdc2be0edf6d0f3614d1aacdba4bca16827409aaf5ea5d3ebd5cb0
Source0:        https://codeload.github.com/apache/velocity-engine/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
# OSGi metadata from the upstream release. Building the bundle plugin
# here would require Velocity through Maven Plugin Tools.
Source1:        %{name}-core-%{version}.mf
Source2:        %{name}-scripting-%{version}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :velocity-engine-core,:velocity-engine-scripting
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  javacc
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.velocity:velocity-master:pom:8)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Velocity evaluates text templates against Java objects. The package
provides the template engine, its standard grammar, and the JSR 223 scripting
engine.

%prep
%autosetup
# Maven reads all parent BOMs before applying the engine module selection.
# The Spring adapters are external to the Maven toolchain.
%pom_disable_module spring5-velocity-support
%pom_disable_module spring-velocity-support
# Generate the parser with the installed tools, avoiding the build cycle
# through the Maven reporting plugins.
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :javacc-maven-plugin velocity-engine-core
%pom_remove_plugin :templating-maven-plugin velocity-engine-core
%pom_remove_plugin :maven-bundle-plugin velocity-engine-core velocity-engine-scripting
%pom_xpath_set pom:manifestFile '${project.basedir}/bundle.mf'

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

cp -p %{SOURCE1} velocity-engine-core/bundle.mf
cp -p %{SOURCE2} velocity-engine-scripting/bundle.mf
for module in velocity-engine-core velocity-engine-scripting; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
