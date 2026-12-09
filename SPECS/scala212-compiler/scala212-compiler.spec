# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global scala_bootstrap %{_libexecdir}/scala212-bootstrap
%global java_home       %{_prefix}/lib64/jvm/java-25-openjdk
%global scala_asm_version 9.9.0-scala-1

Name:           scala212-compiler
Version:        2.12.21
Release:        %autorelease
Summary:        Scala 2.12 compiler
License:        Apache-2.0
URL:            https://www.scala-lang.org/
VCS:            git:https://github.com/scala/scala.git
#!RemoteAsset:  sha256:2f77be2791275ba2b5d5309e8222e38d613b72bbd317981ca64f64c991257a1d
Source0:        https://github.com/scala/scala/archive/refs/tags/v%{version}.tar.gz#/scala-%{version}.tar.gz
# Use the Aliyun Maven Central mirror for the release POM.
#!RemoteAsset:  sha256:4253340c4791b50e487ebebc35832e412279a6a6743d92948904166147fbeaea
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/scala-compiler/%{version}/scala-compiler-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  scala212-bootstrap
BuildRequires:  mvn(org.scala-lang.modules:scala-asm:%{scala_asm_version})
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:%{version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{version})

Requires:       java-headless

%description
The Scala 2.12 compiler and interactive compiler classes. This bootstrap
package omits the optional REPL and Scaladoc frontends, which are not required
when Maven invokes the compiler. Following upstream, the Scala ASM classes are
embedded in the compiler JAR.

%prep
%autosetup -n scala-%{version}

%build
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{version})
scala_xml=$(xmvn-resolve org.scala-lang.modules:scala-xml_2.12)
scala_asm=$(xmvn-resolve org.scala-lang.modules:scala-asm:%{scala_asm_version})
ant=$(xmvn-resolve org.apache.ant:ant)
classpath="$scala_library:$scala_reflect:$scala_xml:$scala_asm:$ant"

install -d target/classes
find src/compiler src/interactive -type f \( -name '*.scala' -o -name '*.java' \) \
    -print | LC_ALL=C sort > target/sources
java -Xmx3g -cp "%{scala_bootstrap}/*" scala.tools.nsc.Main -release:8 \
    -classpath "$classpath" -d target/classes @target/sources
find src/compiler src/interactive -type f -name '*.java' -print | LC_ALL=C sort > target/java-sources
javac --release 8 -encoding UTF-8 -cp "target/classes:$classpath" \
    -d target/classes @target/java-sources

for project in compiler interactive; do
    (cd "src/$project" && find . -type f ! -name '*.scala' ! -name '*.java' \
        -exec cp --parents {} ../../target/classes \;)
done

cat > target/classes/compiler.properties <<'PROPERTIES'
copyright.string=Copyright 2002-2025, LAMP/EPFL and Lightbend, Inc.
maven.version.number=%{version}
osgi.version.number=%{version}.v20261209-VFINAL-rpm
version.number=%{version}
PROPERTIES
cat > target/classes/scala-buildcharacter.properties <<'PROPERTIES'
maven.version.base=%{version}
maven.version.number=%{version}
maven.version.suffix=
osgi.version.number=%{version}.v20261209-VFINAL-rpm
scala-asm.version=%{scala_asm_version}
starr.version=2.12.21-M2
version.number=%{version}
PROPERTIES

# Match the upstream compiler artifact by embedding Scala ASM.
install -d target/embed/asm
(cd target/embed/asm && jar xf "$scala_asm")
install -d target/classes/scala/tools
cp -a target/embed/asm/scala/tools/asm target/classes/scala/tools/
install -pm 0644 target/embed/asm/META-INF/LICENSE.txt scala-asm-LICENSE.txt

install -pm 0644 LICENSE NOTICE target/classes/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: scala.tools.nsc
Implementation-Version: %{version}
MANIFEST
jar --create --file target/scala-compiler.jar --manifest target/manifest.mf -C target/classes .

cp -p %{SOURCE1} target/scala-compiler.pom
python3 - <<'PYEOF'
p = 'target/scala-compiler.pom'
s = open(p).read()
s = s.replace('<version>2.3.0</version>', '<version>2.5.0</version>')
start = s.index('        <dependency>\n            <groupId>jline</groupId>')
end = s.index('        </dependency>\n', start) + len('        </dependency>\n')
s = s[:start] + s[end:]
open(p, 'w').write(s)
PYEOF

%mvn_compat_version org.scala-lang:scala-compiler %{version}
%mvn_artifact target/scala-compiler.pom target/scala-compiler.jar

%install
%mvn_install

%check
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{version})
scala_xml=$(xmvn-resolve org.scala-lang.modules:scala-xml_2.12)
classpath="target/scala-compiler.jar:$scala_library:$scala_reflect:$scala_xml"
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
    -classpath "$scala_library:$scala_xml" -d target/smoke target/Smoke.scala
java -cp "$scala_library:target/smoke" Smoke
jar tf target/scala-compiler.jar | grep -Fx 'scala/tools/nsc/Main.class'
jar tf target/scala-compiler.jar | grep -Fx 'scala/tools/asm/ClassReader.class'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE scala-asm-LICENSE.txt

%changelog
%autochangelog
