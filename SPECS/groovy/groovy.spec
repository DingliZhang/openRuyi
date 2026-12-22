# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           groovy
Version:        6.0.1
Release:        %autorelease
Summary:        Apache Groovy programming language and libraries
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://groovy-lang.org/
VCS:            git:https://github.com/apache/groovy.git
#!RemoteAsset:  sha256:75af033b7f98f039a5372eb606e53657fa4237cbd9b6e72450139810f929daad
Source0:        https://codeload.github.com/apache/groovy/tar.gz/refs/tags/GROOVY_6_0_1#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:aafddf36f3868a27453ab73d9a0de3773769ce65c7f6d3e347dae50286351cdf
Source1:        https://maven.aliyun.com/repository/central/org/apache/groovy/groovy/%{version}/groovy-%{version}.pom
#!RemoteAsset:  sha256:57e73dfb11d6f550204987dd0b6546d6ddf92f9d6d22f99eefe02e82f35f3b1c
Source2:        https://maven.aliyun.com/repository/central/org/apache/groovy/groovy-bom/%{version}/groovy-bom-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.carrotsearch:hppc)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-csv)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-toml)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.formdev:flatlaf)
BuildRequires:  mvn(com.formdev:flatlaf-extras)
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.weisj:jsvg)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.thoughtworks.xstream:xstream)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(info.picocli:picocli)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api:3)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(me.sunlan:antlr4)
BuildRequires:  mvn(me.sunlan:antlr4-annotations)
BuildRequires:  mvn(me.sunlan:antlr4-runtime)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(org.abego.treelayout:org.abego.treelayout.core)
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.ant:ant-launcher)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.commonmark:commonmark)
BuildRequires:  mvn(org.commonmark:commonmark-ext-gfm-tables)
BuildRequires:  mvn(org.jline:jansi-core)
BuildRequires:  mvn(org.jline:jline-builtins)
BuildRequires:  mvn(org.jline:jline-console)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-shell)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jline:jline-terminal-jni)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Apache Groovy is a dynamic programming language for the JVM. The included
modules provide the compiler, console, interactive shell, Ant tasks, Ivy
integration, JSR 223 scripting, templates, JSON, XML, SQL and servlet support.

%prep
%autosetup -n groovy-GROOVY_6_0_1
rm gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} bom.xml
# The core POM imports its own BOM. Keep the BOM available to other projects.
%pom_xpath_remove pom:dependencyManagement
%pom_change_dep org.jline:jansi :jansi-core
%pom_xpath_remove "pom:dependencies/pom:dependency/pom:optional"
%pom_xpath_remove "pom:dependencies/pom:dependency/pom:scope"
# Keep the existing single JAR layout and record the modules' dependencies.
cat > runtime.list <<'COORDS'
com.carrotsearch:hppc
com.fasterxml.jackson.core:jackson-annotations
com.fasterxml.jackson.core:jackson-core
com.fasterxml.jackson.core:jackson-databind
com.fasterxml.jackson.dataformat:jackson-dataformat-csv
com.fasterxml.jackson.dataformat:jackson-dataformat-toml
com.fasterxml.jackson.dataformat:jackson-dataformat-yaml
com.fasterxml.jackson.datatype:jackson-datatype-jsr310
com.formdev:flatlaf
com.formdev:flatlaf-extras
com.github.javaparser:javaparser-core
com.github.weisj:jsvg
com.ibm.icu:icu4j
com.thoughtworks.xstream:xstream
commons-cli:commons-cli
info.picocli:picocli
net.java.dev.jna:jna
org.abego.treelayout:org.abego.treelayout.core
org.antlr:ST4
org.antlr:antlr-runtime
org.apache.ant:ant
org.apache.ant:ant-launcher
org.apache.ivy:ivy
org.commonmark:commonmark
org.commonmark:commonmark-ext-gfm-tables
org.jline:jansi-core
org.jline:jline-builtins
org.jline:jline-console
org.jline:jline-reader
org.jline:jline-shell
org.jline:jline-terminal
org.jline:jline-terminal-jni
org.ow2.asm:asm
org.ow2.asm:asm-analysis
org.ow2.asm:asm-commons
org.ow2.asm:asm-tree
org.ow2.asm:asm-util
org.yaml:snakeyaml
COORDS
while read dep; do
    case "$dep" in
        org.jline:jansi-core|org.apache.ivy:ivy|com.thoughtworks.xstream:xstream) continue ;;
    esac
    %pom_add_dep "$dep:any"
done < runtime.list
%pom_add_dep jakarta.servlet:jakarta.servlet-api:any:provided
# The unversioned JSP coordinate resolves to the javax.servlet API.
%pom_add_dep jakarta.servlet.jsp:jakarta.servlet.jsp-api:3:provided
%mvn_file org.apache.groovy:groovy %{name}/groovy-all
%mvn_alias org.apache.groovy:groovy org.codehaus.groovy:groovy-all org.codehaus.groovy:groovy \
    org.apache.groovy:groovy-ant org.apache.groovy:groovy-astbuilder \
    org.apache.groovy:groovy-cli-commons org.apache.groovy:groovy-cli-picocli \
    org.apache.groovy:groovy-console org.apache.groovy:groovy-contracts \
    org.apache.groovy:groovy-csv org.apache.groovy:groovy-datetime \
    org.apache.groovy:groovy-dateutil org.apache.groovy:groovy-ginq \
    org.apache.groovy:groovy-grape-ivy org.apache.groovy:groovy-groovydoc \
    org.apache.groovy:groovy-groovysh org.apache.groovy:groovy-jmx \
    org.apache.groovy:groovy-json org.apache.groovy:groovy-jsr223 \
    org.apache.groovy:groovy-macro org.apache.groovy:groovy-macro-library \
    org.apache.groovy:groovy-markdown org.apache.groovy:groovy-nio \
    org.apache.groovy:groovy-servlet org.apache.groovy:groovy-sql \
    org.apache.groovy:groovy-swing org.apache.groovy:groovy-templates \
    org.apache.groovy:groovy-toml org.apache.groovy:groovy-typecheckers \
    org.apache.groovy:groovy-xml org.apache.groovy:groovy-yaml

# Relocate the extended ANTLR runtime as upstream does. Hadoop and Hive
# also load the standard ANTLR classes in the same JVM.
mkdir repack
cat > repack/pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.groovy</groupId>
  <artifactId>groovy</artifactId>
  <version>%{version}</version>
</project>
EOF
for dep in antlr4 antlr4-runtime antlr4-annotations; do
    %pom_add_dep "me.sunlan:$dep:any" repack
done
%pom_add_plugin org.apache.maven.plugins:maven-shade-plugin repack '
    <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <artifactSet><includes><include>me.sunlan:*</include></includes></artifactSet>
        <relocations>
            <relocation>
                <pattern>org.antlr.v4</pattern>
                <shadedPattern>groovyjarjarantlr4.v4</shadedPattern>
            </relocation>
        </relocations>
        <filters>
            <filter>
                <artifact>*:*</artifact>
                <excludes>
                    <exclude>**/module-info.class</exclude>
                    <exclude>META-INF/services/javax.annotation.processing.Processor</exclude>
                </excludes>
            </filter>
        </filters>
    </configuration>
    <executions><execution>
        <phase>package</phase><goals><goal>shade</goal></goals>
    </execution></executions>'

%build
out=$PWD/repack/target/classes
mkdir -p "$out" generated
runtime=$(xmvn-resolve -c $(cat runtime.list))
echo "$runtime" > runtime.classpath
cp="$runtime:$(xmvn-resolve -c me.sunlan:{antlr4,antlr4-annotations,antlr4-runtime} \
    com.github.spotbugs:spotbugs-annotations com.google.code.findbugs:jsr305 \
    jakarta.servlet:jakarta.servlet-api jakarta.servlet.jsp:jakarta.servlet.jsp-api:3)"
(
    cd src/antlr
    java -cp "$cp" org.antlr.v4.Tool -o ../../generated -package org.apache.groovy.parser.antlr4 \
        -visitor -no-listener GroovyLexer.g4 GroovyParser.g4
)
find src/main/java generated -name '*.java' | sort > java.list
javac --release 17 -proc:none -encoding UTF-8 -cp "$cp" -d "$out" @java.list
cp -a src/resources/. "$out/"
epoch=${SOURCE_DATE_EPOCH:-$(stat -c %%Y gradle.properties)}
cat > "$out/META-INF/groovy-release-info.properties" <<EOF
ImplementationVersion=%{version}
BundleVersion=%{version}
BuildDate=$(date -u -d "@$epoch" +%%d-%%b-%%Y)
BuildTime=$(date -u -d "@$epoch" +'%%I:%%M %%p')
EOF
java -cp "$out:$cp" org.codehaus.groovy.tools.DgmConverter --info "$out"
find src/main/groovy -name '*.groovy' | sort > core.list
java -cp "$out:$cp" org.codehaus.groovy.tools.FileSystemCompiler \
    -classpath "$out:$cp" -d "$out" @core.list

modules=(ant astbuilder cli-commons cli-picocli console contracts csv datetime \
    dateutil ginq grape-ivy groovydoc groovysh jmx json jsr223 macro \
    macro-library markdown nio servlet sql swing templates toml typecheckers xml \
    yaml)
for m in "${modules[@]}"; do
    find "subprojects/groovy-$m/src/main" ! -path '*/resources/*' \
        \( -name '*.java' -o -name '*.groovy' \)
done | sort > modules.list
java -cp "$out:$cp" org.codehaus.groovy.tools.FileSystemCompiler \
    -classpath "$out:$cp" -j -Jsource=17 -Jtarget=17 -d "$out" @modules.list

# Merge service registrations from the individual Gradle modules.
for m in "${modules[@]}"; do
    res=subprojects/groovy-$m/src/main/resources
    [ -d "$res" ] || continue
    if [ -d "$res/META-INF/services" ]; then
        for f in "$res"/META-INF/services/*; do
            cat "$f" >> "$out/META-INF/services/$(basename "$f")"
            echo >> "$out/META-INF/services/$(basename "$f")"
        done
        rm -r "$res/META-INF/services"
    fi
    cp -a "$res/." "$out/"
done
{
    echo 'moduleName=groovy-all'
    echo 'moduleVersion=%{version}'
    for key in extensionClasses staticExtensionClasses; do
        list=$(for m in "${modules[@]}"; do
            sed -n "s/^ *$key = '\([^']*\)'.*/\1/p" "subprojects/groovy-$m/build.gradle"
        done | paste -sd,)
        echo "$key=$list"
    done
} > "$out/META-INF/groovy/org.codehaus.groovy.runtime.ExtensionModule"
cp LICENSE NOTICE "$out/META-INF/"
cp -p %{_licensedir}/antlr4-groovy/LICENSE.txt LICENSE.antlr4
xmvn --offline --batch-mode -f repack/pom.xml -Dmaven.test.skip=true package

%install
%mvn_artifact -Dtype=pom bom.xml
%mvn_artifact pom.xml repack/target/groovy-%{version}.jar
%mvn_install
libraries=%{_javadir}/%{name}/groovy-all.jar:$(cat runtime.classpath)
install -d %{buildroot}%{_bindir}
while read command main; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
exec "\${JAVA_HOME:+\$JAVA_HOME/bin/}java" \${JAVA_OPTS:-} -cp "$libraries\${CLASSPATH:+:\$CLASSPATH}" "$main" "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done <<'COMMANDS'
groovy groovy.ui.GroovyMain
groovyc org.codehaus.groovy.tools.FileSystemCompiler
grape org.codehaus.groovy.tools.GrapeMain
groovysh org.apache.groovy.groovysh.Main
groovydoc org.codehaus.groovy.tools.groovydoc.Main
groovyConsole groovy.console.ui.Console
COMMANDS

%files -f .mfiles
%doc README.adoc
%license LICENSE NOTICE LICENSE.antlr4
%{_bindir}/groovy
%{_bindir}/groovyc
%{_bindir}/grape
%{_bindir}/groovysh
%{_bindir}/groovydoc
%{_bindir}/groovyConsole

%changelog
%autochangelog
