# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           calcite
Version:        1.33.0
Release:        %autorelease
Summary:        Apache Calcite core SQL parser and optimizer
License:        Apache-2.0
URL:            https://calcite.apache.org/
VCS:            git:https://github.com/apache/calcite.git
#!RemoteAsset:  sha256:d1947ce8126e5c6ed62e63c3f0c63ea8ad68eeb3e2b7c165ad998e253135d298
Source0:        %{maven_central_mirror}/org/apache/calcite/calcite-linq4j/%{version}/calcite-linq4j-%{version}-sources.jar
#!RemoteAsset:  sha256:f60b900e7b8c8c615d322c999bc327a2013881d36e80cbb90caa3a9ddc9584ef
Source1:        %{maven_central_mirror}/org/apache/calcite/calcite-core/%{version}/calcite-core-%{version}-sources.jar
#!RemoteAsset:  sha256:23420aeb00ef9123dbc682cdf0b011b271f216c992114b1b3f6aa5a857383a3e
Source2:        %{maven_central_mirror}/org/apache/calcite/calcite-druid/%{version}/calcite-druid-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.uzaygezen:uzaygezen-core)
BuildRequires:  mvn(com.jayway.jsonpath:json-path)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(net.hydromatic:aggdesigner-algorithm)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-core)
BuildRequires:  mvn(org.apache.calcite.avatica:avatica-metrics)
BuildRequires:  mvn(org.apache.commons:commons-dbcp2)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.janino:commons-compiler)
BuildRequires:  mvn(org.codehaus.janino:janino)
BuildRequires:  mvn(org.immutables:value)
BuildRequires:  mvn(org.locationtech.jts:jts-core)
BuildRequires:  mvn(org.locationtech.jts.io:jts-io-common)
BuildRequires:  mvn(org.locationtech.proj4j:proj4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(joda-time:joda-time)

%description
Apache Calcite is a SQL parser, validator, optimizer, and relational
algebra framework. This bootstrap build retains the core parser,
optimizer, JDBC adapter, spatial type support, and JSON functions. The
optional profiler based on the obsolete Yahoo sketches/memory library is
omitted because that library depends on removed sun.misc.Unsafe APIs.

%prep
%autosetup -c -T
install -d linq core druid
(cd linq && unzip -q %{SOURCE0})
(cd core && unzip -q %{SOURCE1})
(cd druid && unzip -q %{SOURCE2})
# The profiler requires com.yahoo.sketches.memory, whose old implementation
# uses sun.misc.Unsafe and sun.nio.ch internals removed from modern JDKs.
# No other core consumer references Lattices.PROFILER, so remove that
# optional provider while retaining SQL and cache statistic providers.
rm -f core/org/apache/calcite/profile/ProfilerImpl.java \
    core/org/apache/calcite/materialize/ProfilerLatticeStatisticProvider.java
python3 - <<'PYCALCITETRIM'
from pathlib import Path
p = Path('core/org/apache/calcite/materialize/Lattices.java')
s = p.read_text()
block = '''
  /** Statistics provider that uses a profiler. */
  public static final LatticeStatisticProvider.Factory PROFILER =
      ProfilerLatticeStatisticProvider.FACTORY;
'''
if block not in s:
    raise SystemExit('Lattices profiler block not found')
p.write_text(s.replace(block, '\n', 1))
PYCALCITETRIM
cp -p linq/META-INF/LICENSE LICENSE
cp -p linq/META-INF/NOTICE NOTICE
python3 - <<'PYCALCITEPOMS'
from pathlib import Path

def pom(group, artifact, version, deps=()):
    body = ''.join('<dependency><groupId>%s</groupId><artifactId>%s</artifactId><version>%s</version></dependency>' % d for d in deps)
    return ('<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>'
            '<groupId>' + group + '</groupId><artifactId>' + artifact + '</artifactId><version>' + version + '</version>'
            '<packaging>jar</packaging><dependencies>' + body + '</dependencies></project>\n')
Path('calcite-linq4j.pom').write_text(pom('org.apache.calcite','calcite-linq4j','%{version}',[
    ('org.apache.calcite.avatica','avatica-core','1.23.0'),
    ('org.checkerframework','checker-qual','3.12.0'),
    ('org.apiguardian','apiguardian-api','1.1.2')]))
Path('calcite-core.pom').write_text(pom('org.apache.calcite','calcite-core','%{version}',[
    ('org.apache.calcite','calcite-linq4j','%{version}'),
    ('org.apache.calcite.avatica','avatica-core','1.23.0'),
    ('com.google.guava','guava','32.1.3.jre'),
    ('com.fasterxml.jackson.core','jackson-databind','2.21.2'),
    ('com.fasterxml.jackson.dataformat','jackson-dataformat-yaml','2.21.2'),
    ('com.jayway.jsonpath','json-path','2.7.0'),
    ('org.apache.commons','commons-dbcp2','2.9.0'),
    ('org.apache.commons','commons-lang3','3.19.0'),
    ('org.apache.commons','commons-math3','3.6.1'),
    ('commons-codec','commons-codec','1.19.0'),
    ('commons-io','commons-io','2.20.0'),
    ('org.codehaus.janino','janino','3.1.12'),
    ('org.locationtech.jts','jts-core','1.19.0'),
    ('org.locationtech.jts.io','jts-io-common','1.19.0'),
    ('org.locationtech.proj4j','proj4j','1.2.2'),
    ('org.slf4j','slf4j-api','2.0.17')]))
Path('calcite-druid.pom').write_text(pom('org.apache.calcite','calcite-druid','%{version}',[
    ('org.apache.calcite','calcite-core','%{version}'),
    ('org.apache.calcite','calcite-linq4j','%{version}'),
    ('org.apache.calcite.avatica','avatica-core','1.23.0'),
    ('com.fasterxml.jackson.core','jackson-core','2.21.2'),
    ('com.fasterxml.jackson.core','jackson-databind','2.21.2'),
    ('com.google.guava','guava','32.1.3-jre'),
    ('joda-time','joda-time','2.13.0'),
    ('org.apache.commons','commons-lang3','3.19.0'),
    ('org.slf4j','slf4j-api','2.0.17')]))
PYCALCITEPOMS
%mvn_artifact calcite-linq4j.pom target/calcite-linq4j.jar
%mvn_artifact calcite-core.pom target/calcite-core.jar
%mvn_artifact calcite-druid.pom target/calcite-druid.jar

%build
install -d target/linq-classes target/core-classes target/generated-annotations
resolve_cp() {
    result=''
    for coordinate in "$@"; do
        jar=$(xmvn-resolve "$coordinate")
        if [ -z "$result" ]; then result=$jar; else result="$result:$jar"; fi
    done
    printf '%s' "$result"
}
support_cp=$(resolve_cp \
    org.apache.calcite.avatica:avatica-core \
    org.apache.calcite.avatica:avatica-metrics \
    org.apiguardian:apiguardian-api \
    org.checkerframework:checker-qual \
    com.google.guava:guava)
find linq -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/linq-sources
javac --release 11 -encoding UTF-8 -cp "$support_cp" -d target/linq-classes @target/linq-sources
cp -p linq/META-INF/LICENSE linq/META-INF/NOTICE target/linq-classes/ 2>/dev/null || true
jar --create --file target/calcite-linq4j.jar -C target/linq-classes .
core_cp="target/calcite-linq4j.jar:$support_cp"
for coordinate in \
    com.fasterxml.jackson.core:jackson-annotations \
    com.fasterxml.jackson.core:jackson-core \
    com.fasterxml.jackson.core:jackson-databind \
    com.fasterxml.jackson.dataformat:jackson-dataformat-yaml \
    com.google.code.findbugs:jsr305 \
    com.google.errorprone:error_prone_annotations \
    com.google.protobuf:protobuf-java \
    com.google.uzaygezen:uzaygezen-core \
    com.jayway.jsonpath:json-path \
    commons-codec:commons-codec \
    commons-io:commons-io \
    javax.annotation:javax.annotation-api \
    net.hydromatic:aggdesigner-algorithm \
    org.apache.commons:commons-dbcp2 \
    org.apache.commons:commons-lang3 \
    org.apache.commons:commons-math3 \
    org.apache.commons:commons-pool2 \
    org.codehaus.janino:commons-compiler \
    org.codehaus.janino:janino \
    org.immutables:value \
    org.locationtech.jts:jts-core \
    org.locationtech.jts.io:jts-io-common \
    org.locationtech.proj4j:proj4j \
    org.slf4j:slf4j-api; do
    core_cp="$core_cp:$(xmvn-resolve "$coordinate")"
done
find core -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/core-sources
immutables_jar=$(xmvn-resolve org.immutables:value)
processor_cp="$immutables_jar:$core_cp"
javac -source 11 -target 11 -encoding UTF-8 -cp "$core_cp" \
    -processorpath "$processor_cp" -s target/generated-annotations \
    --add-exports jdk.compiler/com.sun.tools.javac.api=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.code=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.model=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.tree=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED \
    -d target/core-classes @target/core-sources
cp -p core/META-INF/LICENSE core/META-INF/NOTICE target/core-classes/ 2>/dev/null || true
jar --create --file target/calcite-core.jar -C target/core-classes .
install -d target/druid-classes target/generated-druid-annotations
druid_cp="target/calcite-core.jar:target/calcite-linq4j.jar:$core_cp:$(xmvn-resolve joda-time:joda-time)"
find druid -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/druid-sources
javac -source 11 -target 11 -encoding UTF-8 -cp "$druid_cp" \
    -processorpath "$processor_cp:$druid_cp" -s target/generated-druid-annotations \
    --add-exports jdk.compiler/com.sun.tools.javac.api=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.code=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.model=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.tree=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED \
    -d target/druid-classes @target/druid-sources
cp -p druid/META-INF/LICENSE druid/META-INF/NOTICE target/druid-classes/ 2>/dev/null || true
jar --create --file target/calcite-druid.jar -C target/druid-classes .

%install
%mvn_install

%check
jar tf target/calcite-linq4j.jar | grep -Fx 'org/apache/calcite/linq4j/Enumerable.class'
jar tf target/calcite-core.jar | grep -Fx 'org/apache/calcite/sql/parser/impl/SqlParserImpl.class'
jar tf target/calcite-core.jar | grep -Fx 'org/apache/calcite/adapter/enumerable/ImmutableEnumerableCalcRule.class'
jar tf target/calcite-core.jar | grep -Fx 'org/apache/calcite/runtime/JsonFunctions.class'
jar tf target/calcite-druid.jar | grep -Fx 'org/apache/calcite/adapter/druid/DruidTable.class'
if jar tf target/calcite-core.jar | grep -q 'ProfilerImpl'; then exit 1; fi

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
