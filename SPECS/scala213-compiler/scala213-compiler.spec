# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global scala_bootstrap %{_libexecdir}/scala213-bootstrap
%global java_home       %{_prefix}/lib64/jvm/java-25-openjdk
%global scala_asm_version 9.9.0-scala-1
%global jline_version 3.29.0

Name:           scala213-compiler
Version:        2.13.18
Release:        %autorelease
Summary:        Scala 2.13 compiler
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:7eb4e84b20967e49540c288214816f826314bae6c44ec81800b0426a885cd438
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{version}.tar.gz#/scala-%{version}.tar.gz
# Use the Aliyun Maven Central mirror for the release POM.
#!RemoteAsset:  sha256:eb02cef7faa0c4dee7be6a983e8ee93f7fe16ffc3e7c0163c597f1f5c441486a
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/scala-compiler/%{version}/scala-compiler-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  scala213-bootstrap
BuildRequires:  mvn(io.github.java-diff-utils:java-diff-utils)
BuildRequires:  mvn(org.jline:jline::jdk8:)
BuildRequires:  mvn(org.scala-lang.modules:scala-asm:%{scala_asm_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{version})

Requires:       java-headless

%description
The Scala 2.13 compiler, including the interactive compiler, Scaladoc, REPL,
and REPL shell classes. Following upstream, the Scala ASM and java-diff-utils
classes are embedded in the compiler JAR; JLine remains an external dependency.

%prep
%autosetup -n scala-%{version}

%build
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{version})
scala_asm=$(xmvn-resolve org.scala-lang.modules:scala-asm:%{scala_asm_version})
diffutils=$(xmvn-resolve io.github.java-diff-utils:java-diff-utils)
jline=$(xmvn-resolve org.jline:jline)
classpath="$scala_library:$scala_reflect:$scala_asm:$diffutils:$jline"

install -d target/classes
find src/compiler src/interactive src/scaladoc src/repl src/repl-frontend \
    -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > target/sources
java -Xmx3g -cp "%{scala_bootstrap}/*" scala.tools.nsc.Main -release:8 \
    -classpath "$classpath" -d target/classes @target/sources
find src/compiler src/interactive src/scaladoc src/repl src/repl-frontend \
    -type f -name '*.java' -print | LC_ALL=C sort > target/java-sources
javac --release 8 -encoding UTF-8 -cp "target/classes:$classpath" \
    -d target/classes @target/java-sources

# Include the resources of the compiler subprojects packaged in the upstream
# scala-compiler artifact.
for project in compiler interactive scaladoc repl repl-frontend; do
    (cd "src/$project" && find . -type f ! -name '*.scala' ! -name '*.java' \
        -exec cp --parents {} ../../target/classes \;)
done

cat > target/classes/compiler.properties <<'PROPERTIES'
copyright.string=Copyright 2002-2025, LAMP/EPFL and Lightbend, Inc. dba Akka
maven.version.number=%{version}
osgi.version.number=%{version}.v20261209-VFINAL-rpm
shell.banner=%%n     ________ ___   / /  ___%%n    / __/ __// _ | / /  / _ |%%n  __\\ \\/ /__/ __ |/ /__/ __ |%%n /____/\\___/_/ |_/____/_/ | |%%n                          |/  %%s
version.number=%{version}
PROPERTIES
cat > target/classes/scala-buildcharacter.properties <<'PROPERTIES'
jline.version=%{jline_version}
maven.version.base=%{version}
maven.version.number=%{version}
maven.version.suffix=
osgi.version.number=%{version}.v20261209-VFINAL-rpm
scala-asm.version=%{scala_asm_version}
starr.version=2.13.17
version.number=%{version}
PROPERTIES
install -d target/classes/META-INF/services
cat > target/classes/META-INF/services/javax.script.ScriptEngineFactory <<'SERVICE_EOF'
scala.tools.nsc.interpreter.shell.Scripted$Factory
SERVICE_EOF

# Match the upstream compiler artifact by embedding Scala ASM and
# java-diff-utils. JLine is intentionally left as a normal external dependency.
install -d target/embed/asm target/embed/diffutils
(cd target/embed/asm && jar xf "$scala_asm")
install -d target/classes/scala/tools
cp -a target/embed/asm/scala/tools/asm target/classes/scala/tools/
install -pm 0644 target/embed/asm/META-INF/LICENSE.txt scala-asm-LICENSE.txt
(cd target/embed/diffutils && jar xf "$diffutils")
install -d target/classes/com/github
cp -a target/embed/diffutils/com/github/difflib target/classes/com/github/

install -pm 0644 LICENSE NOTICE target/classes/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: scala.tools.nsc
Implementation-Version: %{version}
MANIFEST
jar --create --file target/scala-compiler.jar --manifest target/manifest.mf -C target/classes .

%mvn_compat_version org.scala-lang:scala-compiler %{version}
%mvn_artifact %{SOURCE1} target/scala-compiler.jar

%install
%mvn_install

%check
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{version})
jline=$(xmvn-resolve org.jline:jline)
classpath="target/scala-compiler.jar:$scala_library:$scala_reflect:$jline"
java -cp "$classpath" scala.tools.nsc.Main -version 2>&1 | grep -F 'version %{version}'
install -d target/smoke
cat > target/Smoke.scala <<'SCALA'
object Smoke {
  def main(args: Array[String]): Unit = {
    require(List(1, 2, 3).map(_ * 2).sum == 12)
  }
}
SCALA
java -Xmx2g -cp "$classpath" scala.tools.nsc.Main -release:8 \
    -classpath "$scala_library" -d target/smoke target/Smoke.scala
java -cp "$scala_library:target/smoke" Smoke
jar tf target/scala-compiler.jar | grep -Fx 'scala/tools/nsc/Main.class'
jar tf target/scala-compiler.jar | grep -Fx 'scala/tools/asm/ClassReader.class'
jar tf target/scala-compiler.jar | grep -Fx 'com/github/difflib/DiffUtils.class'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE scala-asm-LICENSE.txt

%changelog
%autochangelog
