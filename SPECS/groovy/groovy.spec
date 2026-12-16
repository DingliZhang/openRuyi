# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag GROOVY_2_4_21

Name:           groovy
Version:        2.4.21
Release:        %autorelease
Summary:        Dynamic programming language and compiler for the JVM
License:        Apache-2.0 AND BSD-3-Clause AND CC-BY-2.5 AND MIT
URL:            https://groovy-lang.org/
VCS:            git:https://github.com/apache/groovy.git
#!RemoteAsset:  sha256:51936cd03e54e6797d96d0e5e21d625839594a904f04691941c228c707ccb3ee
Source0:        https://codeload.github.com/apache/%{name}/tar.gz/refs/tags/%{tag}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:3b31bb28cdca5f3d184a15db5e28f7fe4cb96d77c154d3cae6e4a0ae10704294
Source1:        https://maven.aliyun.com/repository/central/org/codehaus/groovy/%{name}-all/%{version}/%{name}-all-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(antlr:antlr)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.ant:ant-launcher)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%patchlist
# Disambiguate array overloads and use the AWT clipboard permission.
2000-use-current-javac.patch
# Omit optional AST dumps that depend on XStream.
2001-omit-xstream-ast-dumps.patch
# Use the system JLine and Jansi 2 APIs.
2002-use-system-jansi.patch
# Port to Servlet API 3.1.
2003-port-to-servlet-3.1.patch

%description
Apache Groovy provides a compiler, interpreter and runtime for the JVM.
The groovy-all library includes Ant tasks, Grape dependency resolution,
JSR 223 scripting, templates and support for SQL, JSON and XML.

%prep
%autosetup -n %{name}-%{tag} -p1
rm gradle/wrapper/gradle-wrapper.jar
rm src/main/org/codehaus/groovy/control/XStreamUtils.java

# Both copies of the POSIX parser have identical implementations. Keep
# the Groovy package to avoid splitting the system Commons CLI package.
rm src/main/org/apache/commons/cli/GroovyInternalPosixParser.java
sed -i -e 's/org.apache.commons.cli.GroovyInternalPosixParser/org.codehaus.groovy.cli.GroovyPosixParser/g' \
    -e 's/GroovyInternalPosixParser/GroovyPosixParser/g' \
    src/main/groovy/ui/GroovyMain.java \
    src/main/org/codehaus/groovy/tools/{FileSystemCompiler.java,GrapeMain.groovy} \
    subprojects/groovy-ant/src/main/java/org/codehaus/groovy/ant/Groovyc.java

cp -p %{SOURCE1} pom.xml

# The published aggregate POM duplicates Ant and assumes relocated copies
# of ANTLR, ASM and Commons CLI. Use external libraries for these classes.
%pom_xpath_remove pom:dependencies/pom:dependency
for dep in antlr:antlr commons-cli:commons-cli org.apache.ant:ant org.apache.ant:ant-launcher \
           org.apache.ivy:ivy org.fusesource.jansi:jansi jline:jline \
           org.ow2.asm:{asm,asm-analysis,asm-commons,asm-tree,asm-util}; do
    %pom_add_dep "$dep:any"
done
%pom_add_dep javax.servlet:javax.servlet-api:any:provided
%pom_add_dep javax.servlet.jsp:javax.servlet.jsp-api:any:provided

%pom_xpath_set pom:project/pom:packaging bundle
%pom_xpath_inject pom:project '<properties><project.build.sourceEncoding>UTF-8</project.build.sourceEncoding></properties>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Bundle-SymbolicName>groovy-all</Bundle-SymbolicName>
        <Main-Class>groovy.ui.GroovyMain</Main-Class>
        <Implementation-Version>%{version}</Implementation-Version>
        <Export-Package>groovy.*,org.apache.groovy.*,org.codehaus.groovy.*</Export-Package>
        <Include-Resource>META-INF=target/classes/META-INF</Include-Resource>
        <Import-Package>javax.servlet*;resolution:=optional,*</Import-Package>
      </instructions>
    </configuration>'

%build -p
base=src/main/org/codehaus/groovy
out=target/classes
mkdir -p "$base"/antlr/{parser,java} "$out"/{META-INF,org/codehaus/groovy/runtime}
cp=$(xmvn-resolve -c antlr:antlr commons-cli:commons-cli org.apache.ant:ant \
    org.apache.ant:ant-launcher org.apache.ivy:ivy org.fusesource.jansi:jansi \
    jline:jline org.ow2.asm:{asm,asm-analysis,asm-commons,asm-tree,asm-util})
java -cp "$cp" antlr.Tool -o "$base/antlr/parser" "$base/antlr/groovy.g"
java -cp "$cp" antlr.Tool -o "$base/antlr/java" "$base/antlr/java/java.g"

# Run the ASM generator from the upstream Gradle task before the Java
# compiler classes are available. Its bytecode instructions are Java too.
{
    echo 'import org.objectweb.asm.*;'
    echo 'import static org.objectweb.asm.Opcodes.*;'
    echo 'class GenerateExceptionUtils { public static void main(String[] args) throws Exception {'
    sed -n '/ClassWriter cw =/,/cw.visitEnd();/p' gradle/utils.gradle | tr "'" '"'
    echo 'java.nio.file.Files.write(java.nio.file.Paths.get(args[0]), cw.toByteArray()); }}'
} > target/GenerateExceptionUtils.java
java -cp "$cp" target/GenerateExceptionUtils.java "$out/org/codehaus/groovy/runtime/ExceptionUtils.class"

# The Java sources contain the compiler. It can compile Groovy code from
# the same source tree without any previously installed Groovy binary.
find src/main -name '*.java' | sort > target/java.list
javac --release 8 -encoding UTF-8 -cp "$out:$cp" -d "$out" @target/java.list
cp -pr src/main/META-INF src/resources/groovy "$out/"
epoch=${SOURCE_DATE_EPOCH:-$(stat -c %%Y gradle.properties)}
sed -i -e 's/#ImplementationVersion#/%{version}/;s/#BundleVersion#/%{version}/' \
    -e "s/#BuildDate#/$(date -u -d "@$epoch" +%%d-%%b-%%Y)/" \
    -e "s/#BuildTime#/$(date -u -d "@$epoch" +'%%I:%%M %%p')/" \
    "$out/META-INF/groovy-release-info.properties"
java -cp "$out:$cp" org.codehaus.groovy.tools.DgmConverter --info "$out"
find src/main -name '*.groovy' | sort > target/groovy.list
java -cp "$out:$cp" org.codehaus.groovy.tools.FileSystemCompiler -d "$out" @target/groovy.list

# Exclude tests, the BSF adapter and the QDox 1 documentation generator.
# The Groovydoc API and the Ant tasks are built with the other modules.
modules=(subprojects/groovy-{ant,console,groovydoc,groovysh,jmx,json,jsr223,nio,servlet,sql,swing,templates,xml}/src/main)
find "${modules[@]}" ! -path '*/resources/*' \( -name '*.java' -o -name '*.groovy' \) \
    | sort > target/groovy-modules.list
api=$(xmvn-resolve -c javax.servlet:javax.servlet-api javax.servlet.jsp:javax.servlet.jsp-api)
java -cp "$out:$cp:$api" org.codehaus.groovy.tools.FileSystemCompiler \
    -classpath "$out:$cp:$api" -j -Jsource=8 -Jtarget=8 -d "$out" @target/groovy-modules.list
for module in "${modules[@]}"; do
    if [ -d "$module/resources" ]; then
        cp -pr "$module/resources/." "$out/"
    fi
done

# Merge the individual extension points as in gradle/assemble.gradle.
{
    echo 'moduleName=groovy-all'
    echo 'moduleVersion=%{version}'
    for key in extensionClasses staticExtensionClasses; do
        list=$(sed -n "s/^ *$key = '\([^']*\)'.*/\1/p" subprojects/groovy-{jsr223,nio,sql,swing,xml}/build.gradle | paste -sd,)
        echo "$key=$list"
    done
} > "$out/META-INF/services/org.codehaus.groovy.runtime.ExtensionModule"
cp LICENSE NOTICE "$out/META-INF/"
mkdir -p "$out/META-INF/licenses"
cp licenses/{jline2,jsr223,normalize-stylesheet}-license.txt "$out/META-INF/licenses/"
echo "$cp" > target/runtime.classpath

%install -a
# Resolve the architecture-specific Jansi jar at build time.
libraries=%{_javadir}/%{name}/groovy-all.jar:$(cat target/runtime.classpath)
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
groovysh org.codehaus.groovy.tools.shell.Main
groovydoc org.codehaus.groovy.tools.groovydoc.Main
groovyConsole groovy.ui.Console
COMMANDS

%files -f .mfiles
%doc README.adoc
%license LICENSE NOTICE licenses/{jline2,jsr223,normalize-stylesheet}-license.txt
%{_bindir}/groovy
%{_bindir}/groovyc
%{_bindir}/grape
%{_bindir}/groovysh
%{_bindir}/groovydoc
%{_bindir}/groovyConsole

%changelog
%autochangelog
