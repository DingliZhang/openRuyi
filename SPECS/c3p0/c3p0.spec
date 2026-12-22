# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           c3p0
Version:        0.15.1
Release:        %autorelease
Summary:        JDBC connection and statement pooling library
License:        LGPL-2.1-or-later OR EPL-1.0
URL:            https://github.com/swaldman/c3p0
VCS:            git:https://github.com/swaldman/c3p0.git
#!RemoteAsset:  sha256:79cea666fdcdd5be26745ea51d069610d240bd9b76a38652b00e34ccd0af8cfa
Source0:        https://codeload.github.com/swaldman/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:76bd6addaf27b8b066ff9724e28ec6a32232182378ecb52fa7f10a60143f3ff6
Source1:        https://maven.aliyun.com/repository/central/com/mchange/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dmaven.compiler.useIncrementalCompilation=false

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.mchange:mchange-commons-java)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
c3p0 supplies JDBC data sources that pool connections and prepared
statements. It includes JavaBeans metadata for configuring data sources.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/java
mv src/com src/main/java/
mv resources src/main/
%pom_add_plugin :maven-jar-plugin . '
    <configuration>
      <archive>
        <manifestEntries>
          <Automatic-Module-Name>com.mchange.v2.c3p0</Automatic-Module-Name>
        </manifestEntries>
      </archive>
    </configuration>'

%build -p
# Compile the generators separately from the published JDBC library.
cp=$(xmvn-resolve com.mchange:mchange-commons-java)
mkdir -p target/{generators,classes}
find bean/src beanInfo/src proxy/src src-proxy-interface -name '*.java' | LC_ALL=C sort > generators.list
javac -encoding UTF-8 -classpath "$cp" -d target/generators @generators.list
gen="target/generators:$cp"
java=src/main/java
base=com/mchange/v2/c3p0
mkdir -p "$java/$base/subst"
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-$(stat -c %%Y build.mill)}"
export TZ=UTC

# Expand the version and logging templates from the Mill build. The same
# ordered resource list is used by c3p0 and the mchange logging library.
debug=$(sed -n 's/^  val Debug = \([^ ]*\).*/\1/p' build.mill)
trace=$(sed -n 's/^  val Trace = \([^ ]*\).*/\1/p' build.mill)
timestamp=$(date -u -d "@$SOURCE_DATE_EPOCH" +%%FT%%TZ)
sed -n '/s"""|package com.mchange.v2.c3p0.subst;/,/|""".stripMargin/ {
    /|""".stripMargin/d
    s/^[^|]*|//p
}' build.mill | sed -e 's/${version}/%{version}/' -e "s/[$]{Debug}/$debug/" \
    -e "s/[$]{Trace}/$trace/" -e "s/[$]{timestamp}/$timestamp/" > "$java/$base/subst/C3P0Substitutions.java"
paths=src/main/resources/mlog-config-resource-paths.txt
sed -n '/^  val mlogC3P0SharedResourcePathsConfig = Seq(/,/^  );/s/^    "\(.*\)",$/\1/p' build.mill > "$paths"
entries=$(sed 's/.*/"&"/' "$paths" | paste -sd, -)
sed -n '/s"""|package com.mchange.v2.c3p0.cfg;/,/|""".stripMargin/ {
    /|""".stripMargin/d
    s/^[^|]*|//p
}' build.mill | sed "s@[$]{mlogC3P0SharedResourcePathsConfig.*}};@$entries};@" \
    > "$java/$base/cfg/MLogC3P0SharedResources.java"

java -classpath "$gen" com.mchange.v2.debug.DebugGen --packages=com.mchange \
    --codebase="$java" --outputbase="$java" --recursive --debug="$debug" --trace="$trace"
cp -a src-proxy-interface/. "$java/"
java -classpath "$gen" com.mchange.v2.c3p0.codegen.BeangenDataSourceGenerator \
    "bean/beangen/$base/impl" "$java/$base/impl"
java -classpath "$gen" com.mchange.v2.c3p0.codegen.JdbcProxyGenerator "$java"

# BeanInfo generation reflects on the compiled data sources. Maven compiles
# the resulting descriptors and packages them with the other classes.
find "$java" -name '*.java' | LC_ALL=C sort > main.list
javac --release 11 -encoding UTF-8 -classpath "$cp" -d target/classes @main.list
beans=$(sed -n '/^  val BeanInfoGenClasses = Seq(/,/^  )/s/^    "\(.*\)",$/\1/p' build.mill)
java -classpath "$gen:target/classes:src/main/resources" \
    com.mchange.v2.c3p0.beaninfo.C3P0BeanInfoGen $beans "$java"

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-EPL LICENSE-LGPL

%changelog
%autochangelog
