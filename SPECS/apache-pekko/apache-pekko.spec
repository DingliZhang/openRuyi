# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           apache-pekko
Version:        1.4.0
Release:        %autorelease
Summary:        Apache Pekko actor runtime
License:        Apache-2.0
URL:            https://pekko.apache.org/
VCS:            git:https://github.com/apache/incubator-pekko.git
#!RemoteAsset:  sha256:78eb2ce4ed69ad715f18d7578e029e9b1d52c226904808c02bc9bce599ec11a2
Source0:        %{maven_central_mirror}/org/apache/pekko/pekko-actor_2.12/%{version}/pekko-actor_2.12-%{version}-sources.jar
#!RemoteAsset:  sha256:1cb13ab4f4c42d7abd23fc0af7d64148a5dc89cd539160eaca06bf22639e7322
Source1:        %{maven_central_mirror}/org/apache/pekko/pekko-slf4j_2.12/%{version}/pekko-slf4j_2.12-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.typesafe:config) = 1.4.5
BuildRequires:  mvn(org.scala-lang.modules:scala-java8-compat_2.12) = 1.0.2
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.12)
BuildRequires:  mvn(org.scala-lang:scala-compiler) = 2.12.21
BuildRequires:  mvn(org.scala-lang:scala-library) = 2.12.21
BuildRequires:  mvn(org.scala-lang:scala-reflect) = 2.12.21
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
%description
Apache Pekko actor runtime and SLF4J integration. This package builds the
actor and slf4j modules needed by Apache Flink.
%prep
%autosetup -c -T
mkdir actor-src slf4j-src
(cd actor-src && unzip -q %{SOURCE0})
(cd slf4j-src && unzip -q %{SOURCE1})
cp -p actor-src/META-INF/LICENSE LICENSE
cp -p actor-src/META-INF/NOTICE NOTICE
cat > pekko-actor.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.pekko</groupId><artifactId>pekko-actor_2.12</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.scala-lang.modules</groupId><artifactId>scala-java8-compat_2.12</artifactId><version>1.0.2</version></dependency><dependency><groupId>com.typesafe</groupId><artifactId>config</artifactId><version>1.4.5</version></dependency></dependencies></project>
POM
cat > pekko-slf4j.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.pekko</groupId><artifactId>pekko-slf4j_2.12</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>2.12.21</version></dependency><dependency><groupId>org.apache.pekko</groupId><artifactId>pekko-actor_2.12</artifactId><version>%{version}</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
%build
scala_library=$(xmvn-resolve org.scala-lang:scala-library:2.12.21)
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:2.12.21)
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:2.12.21)
scala_xml=$(xmvn-resolve org.scala-lang.modules:scala-xml_2.12)
config_jar=$(xmvn-resolve com.typesafe:config:1.4.5)
compat_jar=$(xmvn-resolve org.scala-lang.modules:scala-java8-compat_2.12:1.0.2)
slf4j_jar=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
compiler_cp="$scala_compiler:$scala_library:$scala_reflect:$scala_xml"
actor_cp="$scala_library:$config_jar:$compat_jar"
install -d target/actor-classes target/slf4j-classes
find actor-src -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > target/actor-sources
java -Xmx3g -cp "$compiler_cp" scala.tools.nsc.Main -release:11 \
    -classpath "$actor_cp" -d target/actor-classes @target/actor-sources
find actor-src -type f -name '*.java' -print | LC_ALL=C sort > target/actor-java-sources
javac --release 11 -encoding UTF-8 -cp "target/actor-classes:$actor_cp" \
    -d target/actor-classes @target/actor-java-sources
cp -p actor-src/reference.conf actor-src/version.conf target/actor-classes/
jar --create --file target/pekko-actor.jar -C target/actor-classes .
find slf4j-src -type f \( -name '*.scala' -o -name '*.java' \) -print | LC_ALL=C sort > target/slf4j-sources
java -Xmx1g -cp "$compiler_cp" scala.tools.nsc.Main -release:11 \
    -classpath "$scala_library:target/pekko-actor.jar:$slf4j_jar" \
    -d target/slf4j-classes @target/slf4j-sources
jar --create --file target/pekko-slf4j.jar -C target/slf4j-classes .
%mvn_artifact pekko-actor.pom target/pekko-actor.jar
%mvn_artifact pekko-slf4j.pom target/pekko-slf4j.jar
%install
%mvn_install
%check
jar tf target/pekko-actor.jar | grep -Fx 'org/apache/pekko/actor/ActorSystem.class'
jar tf target/pekko-actor.jar | grep -Fx 'reference.conf'
jar tf target/pekko-slf4j.jar | grep -F 'org/apache/pekko/event/slf4j/Slf4jLogger.class'
%files -f .mfiles
%doc NOTICE
%license LICENSE
%changelog
%autochangelog
