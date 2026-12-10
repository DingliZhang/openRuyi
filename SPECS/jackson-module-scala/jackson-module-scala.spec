# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
%global scala_version 2.13.18

Name:           jackson-module-scala
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson Scala module for Scala 2.13
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-module-scala
VCS:            git:https://github.com/FasterXML/jackson-module-scala.git
#!RemoteAsset:  sha256:67535199ce62238e5f1180ecc1ee1ec9210aff141383581679e9c683fa52a601
Source0:        %{maven_central_mirror}/com/fasterxml/jackson/module/jackson-module-scala_2.13/%{version}/jackson-module-scala_2.13-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations) = 2.21
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core) = %{version}
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = %{version}
BuildRequires:  mvn(com.thoughtworks.paranamer:paranamer) = 2.8
BuildRequires:  mvn(org.scala-lang:scala-compiler:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{scala_version})

%description
Jackson datatype module for Scala collections, options, tuples, case classes,
and Scala object serialization.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cat > jackson-module-scala_2.13.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.fasterxml.jackson.module</groupId>
  <artifactId>jackson-module-scala_2.13</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>%{scala_version}</version></dependency>
    <dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-core</artifactId><version>%{version}</version></dependency>
    <dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-annotations</artifactId><version>2.21</version></dependency>
    <dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-databind</artifactId><version>%{version}</version></dependency>
    <dependency><groupId>com.thoughtworks.paranamer</groupId><artifactId>paranamer</artifactId><version>2.8</version></dependency>
  </dependencies>
</project>
POM

%build
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:%{scala_version})
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{scala_version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{scala_version})
jackson="$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind)"
paranamer=$(xmvn-resolve com.thoughtworks.paranamer:paranamer:2.8)
classpath="$scala_library:$scala_reflect:$jackson:$paranamer"

install -d target/classes
find com -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > sources
java -Xmx2g -cp "$scala_compiler:$scala_library:$scala_reflect" scala.tools.nsc.Main \
    -release:21 -classpath "$classpath" -d target/classes @sources
find com -type f -name '*.java' -print | LC_ALL=C sort > target/java-sources
javac --release 8 -encoding UTF-8 -cp "target/classes:$classpath" -d target/classes @target/java-sources
install -d target/classes/com/fasterxml/jackson/module/scala
cat > target/classes/com/fasterxml/jackson/module/scala/build.properties <<'PROPERTIES'
version=%{version}
groupId=com.fasterxml.jackson.module
artifactId=jackson-module-scala
PROPERTIES
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/jackson-module-scala_2.13.jar -C target/classes .
%mvn_artifact jackson-module-scala_2.13.pom target/jackson-module-scala_2.13.jar

%install
%mvn_install

%check
jar tf target/jackson-module-scala_2.13.jar | grep -Fx 'com/fasterxml/jackson/module/scala/DefaultScalaModule.class'
jar tf target/jackson-module-scala_2.13.jar | grep -Fx 'META-INF/services/com.fasterxml.jackson.databind.Module'
jar tf target/jackson-module-scala_2.13.jar | grep -Fx 'com/fasterxml/jackson/module/scala/build.properties'
jar tf target/jackson-module-scala_2.13.jar | grep -Fx 'com/fasterxml/jackson/module/scala/deser/ContainerDeserializerWithNullValueAsEmpty.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
