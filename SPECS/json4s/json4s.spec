# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
%global scala_version 2.13.18
Name:           json4s
Version:        4.0.7
Release:        %autorelease
Summary:        JSON library for Scala
License:        Apache-2.0
URL:            https://github.com/json4s/json4s
VCS:            git:https://github.com/json4s/json4s.git
#!RemoteAsset:  sha256:c22faff5e7c7e61a109f1e4544af0bf53234ee42a769e202e569660227b400ae
Source0:        %{maven_central_mirror}/org/json4s/json4s-ast_2.13/%{version}/json4s-ast_2.13-%{version}-sources.jar
#!RemoteAsset:  sha256:c1451c1793bd12e1f57b8844a20c05a71b9ff5e7c443a44f18339ea34ebe5c19
Source1:        %{maven_central_mirror}/org/json4s/json4s-core_2.13/%{version}/json4s-core_2.13-%{version}-sources.jar
#!RemoteAsset:  sha256:a1d28f289e861a8ecb356e091861bb6365210428c57926c4ddea242cd8e542e2
Source2:        %{maven_central_mirror}/org/json4s/json4s-scalap_2.13/%{version}/json4s-scalap_2.13-%{version}-sources.jar
#!RemoteAsset:  sha256:e9d0c22df3e0d06dd5427462af227b96bd41e0353a2193a7cccf76bce2dff21b
Source3:        %{maven_central_mirror}/org/json4s/json4s-jackson-core_2.13/%{version}/json4s-jackson-core_2.13-%{version}-sources.jar
#!RemoteAsset:  sha256:a37699ab779bcf91c58a56c8c19666341486177df87b6dc0340730f11179ac4f
Source4:        %{maven_central_mirror}/org/json4s/json4s-jackson_2.13/%{version}/json4s-jackson_2.13-%{version}-sources.jar
Source5:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.scala-lang:scala-compiler:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{scala_version})
BuildRequires:  mvn(com.thoughtworks.paranamer:paranamer) = 2.8
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = 2.14.3
%description
JSON library for Scala. This package builds the AST, core, Scalap, and
Jackson-backed modules used by Apache Spark.
%prep
%autosetup -c -T
for pair in 'ast %{SOURCE0}' 'core %{SOURCE1}' 'scalap %{SOURCE2}' 'jackson-core %{SOURCE3}' 'jackson %{SOURCE4}'; do
    set -- $pair
    install -d "$1-src"
    (cd "$1-src" && unzip -q "$2")
done
cp -p %{SOURCE5} LICENSE
make_pom() {
    cat > "$1.pom" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.json4s</groupId><artifactId>$1_2.13</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies>$2</dependencies></project>
POM
}
scala_dep='<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>%{scala_version}</version></dependency>'
ast_dep='<dependency><groupId>org.json4s</groupId><artifactId>json4s-ast_2.13</artifactId><version>%{version}</version></dependency>'
scalap_dep='<dependency><groupId>org.json4s</groupId><artifactId>json4s-scalap_2.13</artifactId><version>%{version}</version></dependency>'
core_dep='<dependency><groupId>org.json4s</groupId><artifactId>json4s-core_2.13</artifactId><version>%{version}</version></dependency>'
jackson_core_dep='<dependency><groupId>org.json4s</groupId><artifactId>json4s-jackson-core_2.13</artifactId><version>%{version}</version></dependency>'
paranamer_dep='<dependency><groupId>com.thoughtworks.paranamer</groupId><artifactId>paranamer</artifactId><version>2.8</version></dependency>'
jackson_dep='<dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-databind</artifactId><version>2.14.3</version></dependency>'
make_pom json4s-ast "$scala_dep"
make_pom json4s-scalap "$scala_dep"
make_pom json4s-core "$scala_dep$ast_dep$scalap_dep$paranamer_dep"
make_pom json4s-jackson-core "$scala_dep$core_dep$jackson_dep"
make_pom json4s-jackson "$scala_dep$core_dep$jackson_core_dep$jackson_dep"
%build
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:%{scala_version})
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{scala_version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{scala_version})
paranamer=$(xmvn-resolve com.thoughtworks.paranamer:paranamer:2.8)
jackson_databind=$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind:2.14.3)
jackson_core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core:2.14.3)
jackson_annotations=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations:2.14.3)
scala_cp="$scala_compiler:$scala_library:$scala_reflect"
compile_scala() {
    module=$1
    shift
    install -d "target/$module-classes"
    find "$module-src" -type f -name '*.scala' -print | LC_ALL=C sort > "target/$module-sources"
    find "$module-src" -type f -name '*.java' -print | LC_ALL=C sort > "target/$module-java-sources"
    if test -s "target/$module-java-sources"; then
        javac --release 8 -cp "$scala_library:$*" -d "target/$module-classes" @"target/$module-java-sources"
    fi
    java -Xmx2g -cp "$scala_cp" scala.tools.nsc.Main \
        -release:8 -classpath "$scala_library:target/$module-classes:$*" -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/json4s-$module.jar" -C "target/$module-classes" .
}
compile_scala ast
compile_scala scalap
compile_scala core target/json4s-ast.jar:target/json4s-scalap.jar:$paranamer
compile_scala jackson-core target/json4s-ast.jar:target/json4s-core.jar:$jackson_databind:$jackson_core:$jackson_annotations
compile_scala jackson target/json4s-ast.jar:target/json4s-core.jar:target/json4s-jackson-core.jar:$jackson_databind:$jackson_core:$jackson_annotations
%mvn_artifact json4s-ast.pom target/json4s-ast.jar
%mvn_artifact json4s-scalap.pom target/json4s-scalap.jar
%mvn_artifact json4s-core.pom target/json4s-core.jar
%mvn_artifact json4s-jackson-core.pom target/json4s-jackson-core.jar
%mvn_artifact json4s-jackson.pom target/json4s-jackson.jar
%install
%mvn_install
%check
jar tf target/json4s-core.jar | grep -Fx 'org/json4s/Formats.class'
jar tf target/json4s-jackson.jar | grep -Fx 'org/json4s/jackson/Serialization.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
