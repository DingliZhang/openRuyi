# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           scala-java8-compat
Version:        1.0.2
Release:        %autorelease
Summary:        Scala Java 8 compatibility library
License:        Apache-2.0
URL:            https://github.com/scala/scala-java8-compat
VCS:            git:https://github.com/scala/scala-java8-compat.git
#!RemoteAsset:  sha256:8ce92923bf44cc233c35e0d181238df3f080cc15ee7e38d812740dc21f0c6285
Source0:        %{maven_central_mirror}/org/scala-lang/modules/scala-java8-compat_2.12/%{version}/scala-java8-compat_2.12-%{version}-sources.jar
#!RemoteAsset:  sha256:205475fd400f204c567987588b589e21ac083a78fb442365f67c6ea0e224263c
Source1:        https://codeload.github.com/scala/scala-java8-compat/tar.gz/refs/tags/v%{version}
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.12)
BuildRequires:  mvn(org.scala-lang:scala-compiler) = 2.12.21
BuildRequires:  mvn(org.scala-lang:scala-library) = 2.12.21
BuildRequires:  mvn(org.scala-lang:scala-reflect) = 2.12.21
%description
Scala Java 8 compatibility utilities. The upstream source distribution
generates part of the API with Scala code generators; this package runs those
generators with the source-built Scala 2.12 compiler.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
mkdir upstream
tar -xzf %{SOURCE1} -C upstream --strip-components=1
cp -p upstream/project/WrapFnGen.scala upstream/project/CodeGen.scala .
cp -p upstream/LICENSE upstream/NOTICE .
cat > GenDriver.scala <<'SCALA'
import java.nio.file.{Files, Paths}
object GenDriver extends App {
  val out = Paths.get(args(0))
  Files.createDirectories(out)
  Files.write(out.resolve("FunctionConverters.scala"), WrapFnGen.code.getBytes("UTF-8"))
  CodeGen.create212.foreach { case (name, code) =>
    Files.write(out.resolve(name + ".java"), code.getBytes("UTF-8"))
  }
}
SCALA
cat > scala-java8-compat.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.scala-lang.modules</groupId><artifactId>scala-java8-compat_2.12</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency></dependencies></project>
POM
%build
scala_library=$(xmvn-resolve org.scala-lang:scala-library:2.12.21)
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:2.12.21)
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:2.12.21)
scala_xml=$(xmvn-resolve org.scala-lang.modules:scala-xml_2.12)
compiler_cp="$scala_compiler:$scala_library:$scala_reflect:$scala_xml"
install -d target/genclasses target/generated target/classes
java -Xmx2g -cp "$compiler_cp" scala.tools.nsc.Main -release:11 \
    -classpath "$scala_library" -d target/genclasses \
    WrapFnGen.scala CodeGen.scala GenDriver.scala
java -cp "target/genclasses:$scala_library" GenDriver target/generated
(find scala -type f \( -name '*.scala' -o -name '*.java' \) -print; find target/generated -type f -print) | LC_ALL=C sort > target/sources
java -Xmx2g -cp "$compiler_cp" scala.tools.nsc.Main -release:11 \
    -classpath "$scala_library" -d target/classes @target/sources
find scala -type f -name '*.java' -print | LC_ALL=C sort > target/java-sources
if [ -s target/java-sources ]; then
    javac --release 11 -encoding UTF-8 -cp "target/classes:$scala_library" -d target/classes @target/java-sources
fi
jar --create --file target/scala-java8-compat.jar -C target/classes .
%mvn_artifact scala-java8-compat.pom target/scala-java8-compat.jar
%install
%mvn_install
%check
jar tf target/scala-java8-compat.jar | grep -Fx 'scala/compat/java8/Priority1FunctionConverters.class'
jar tf target/scala-java8-compat.jar | grep -F 'scala/compat/java8/functionConverterImpls/FromJavaConsumer.class'
%files -f .mfiles
%doc NOTICE
%license LICENSE
%changelog
%autochangelog
