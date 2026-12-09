# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
%global scala_version 2.13.18

Name:           spark-scala-libs
Version:        1.0
Release:        %autorelease
Summary:        Scala utility libraries required by Apache Spark
License:        Apache-2.0
URL:            https://github.com/bmc/classutil
VCS:            git:https://github.com/bmc/classutil.git
#!RemoteAsset:  sha256:b7a7fc8740152744e5ba04ab4a915d4ccf3b6eb8bc8eeb9ff7579a977d58713b
Source0:        %{maven_central_mirror}/org/scala-lang/modules/scala-collection-compat_2.13/2.0.0/scala-collection-compat_2.13-2.0.0-sources.jar
#!RemoteAsset:  sha256:dd559cc16b6ae620466304d1810ad3f7ca5e76f9cf563fda13fa14dc002b1733
Source1:        %{maven_central_mirror}/org/clapper/grizzled-scala_2.13/4.9.3/grizzled-scala_2.13-4.9.3-sources.jar
#!RemoteAsset:  sha256:129599d9aa977c0dec8ac3ec720b73400bc008f8d9d61a0c12bf70811f420df7
Source2:        %{maven_central_mirror}/org/clapper/classutil_2.13/1.5.1/classutil_2.13-1.5.1-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.scala-lang:scala-compiler:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{scala_version})
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
This package builds the small Scala collection compatibility, Grizzled Scala,
and ClassUtil artifacts needed by Apache Spark.

%prep
%autosetup -c -T
for pair in 'compat %{SOURCE0}' 'grizzled %{SOURCE1}' 'classutil %{SOURCE2}'; do
    set -- $pair
    install -d "$1-src"
    (cd "$1-src" && unzip -q "$2")
done
cat > LICENSE <<'LICENSE_EOF'
Licensed under the Apache License, Version 2.0.
See https://www.apache.org/licenses/LICENSE-2.0
LICENSE_EOF
make_pom() {
    cat > "$1.pom" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>$2</groupId><artifactId>$1</artifactId><version>$3</version><packaging>jar</packaging><dependencies>$4</dependencies></project>
POM
}
scala_dep='<dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>%{scala_version}</version></dependency>'
compat_dep='<dependency><groupId>org.scala-lang.modules</groupId><artifactId>scala-collection-compat_2.13</artifactId><version>2.0.0</version></dependency>'
grizzled_dep='<dependency><groupId>org.clapper</groupId><artifactId>grizzled-scala_2.13</artifactId><version>4.9.3</version></dependency>'
make_pom scala-collection-compat_2.13 org.scala-lang.modules 2.0.0 "$scala_dep"
make_pom grizzled-scala_2.13 org.clapper 4.9.3 "$scala_dep$compat_dep"
make_pom classutil_2.13 org.clapper 1.5.1 "$scala_dep$compat_dep$grizzled_dep"

%build
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:%{scala_version})
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{scala_version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{scala_version})
asm=$(xmvn-resolve org.ow2.asm:asm)
asm_commons=$(xmvn-resolve org.ow2.asm:asm-commons)
asm_util=$(xmvn-resolve org.ow2.asm:asm-util)
scala_cp="$scala_compiler:$scala_library:$scala_reflect"
compile_scala() {
    module=$1
    jarname=$2
    shift 2
    install -d "target/$module-classes"
    find "$module-src" -type f -name '*.scala' -print | LC_ALL=C sort > "target/$module-sources"
    java -Xmx2g -cp "$scala_cp" scala.tools.nsc.Main \
        -release:21 -classpath "$scala_library:$*" -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/$jarname.jar" -C "target/$module-classes" .
}
compile_scala compat scala-collection-compat
compile_scala grizzled grizzled-scala target/scala-collection-compat.jar
compile_scala classutil classutil target/scala-collection-compat.jar:target/grizzled-scala.jar:$asm:$asm_commons:$asm_util
%mvn_artifact scala-collection-compat_2.13.pom target/scala-collection-compat.jar
%mvn_artifact grizzled-scala_2.13.pom target/grizzled-scala.jar
%mvn_artifact classutil_2.13.pom target/classutil.jar

%install
%mvn_install

%check
jar tf target/classutil.jar | grep -Fx 'org/clapper/classutil/ClassFinder.class'
jar tf target/grizzled-scala.jar | grep -F 'grizzled/'
jar tf target/scala-collection-compat.jar | grep -F 'scala/collection/compat/'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
