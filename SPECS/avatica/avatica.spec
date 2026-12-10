# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           avatica
Version:        1.23.0
Release:        %autorelease
Summary:        Apache Calcite Avatica JDBC framework
License:        Apache-2.0
URL:            https://calcite.apache.org/avatica/
VCS:            git:https://github.com/apache/calcite-avatica.git
#!RemoteAsset:  sha256:923dbf5d1b7fd960f0250d143448161e9be8c7feb29f0d31e752042853609049
Source0:        https://archive.apache.org/dist/calcite/apache-calcite-avatica-%{version}/apache-calcite-avatica-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-compiler
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Calcite Avatica is a framework for building JDBC drivers and
remote database services. This bootstrap build omits the optional Apache
HttpComponents-based pooled remote HTTP client implementation.

%prep
%autosetup -n apache-calcite-avatica-%{version}-src
# Remove the optional pooled Apache HttpComponents client. The remaining
# local JDBC, JSON, and protobuf protocol support is sufficient for the
# Calcite bootstrap and does not require the HttpComponents 5 closure.
rm -f core/src/main/java/org/apache/calcite/avatica/remote/AvaticaCommonsHttpClientImpl.java \
    core/src/main/java/org/apache/calcite/avatica/remote/AvaticaHttpClientFactoryImpl.java \
    core/src/main/java/org/apache/calcite/avatica/remote/CommonsHttpClientPoolCache.java \
    core/src/main/java/org/apache/calcite/avatica/remote/HttpClientPoolConfigurable.java
python3 - <<'PYAVATICA'
from pathlib import Path
p = Path('core/src/main/java/org/apache/calcite/avatica/BuiltInConnectionProperty.java')
s = p.read_text()
s = s.replace('import org.apache.calcite.avatica.remote.AvaticaHttpClientFactoryImpl;\n', '')
s = s.replace('      AvaticaHttpClientFactoryImpl.class.getName(), false),', '      null, false),')
if 'AvaticaHttpClientFactoryImpl' in s:
    raise SystemExit('HTTP client factory reference remains')
p.write_text(s)
filtered = Path('core/src/main/java/org/apache/calcite/avatica/util/FilteredConstants.java')
template = Path('core/src/main/java-filtered/org/apache/calcite/avatica/util/FilteredConstants.java')
filtered.parent.mkdir(parents=True, exist_ok=True)
filtered.write_text(template.read_text().replace('${avatica.release.version}', '%{version}'))
PYAVATICA
install -d target/generated-protobuf
%{_libexecdir}/protobuf25/protoc -Icore/src/main/protobuf \
    --java_out=target/generated-protobuf core/src/main/protobuf/*.proto
cat > avatica-core.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.calcite.avatica</groupId><artifactId>avatica-core</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.calcite.avatica</groupId><artifactId>avatica-metrics</artifactId><version>%{version}</version></dependency><dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-databind</artifactId><version>2.21.2</version></dependency><dependency><groupId>com.google.protobuf</groupId><artifactId>protobuf-java</artifactId><version>4.34.0</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
cat > avatica-metrics.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.calcite.avatica</groupId><artifactId>avatica-metrics</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
%mvn_artifact avatica-core.pom target/avatica-core.jar
%mvn_artifact avatica-metrics.pom target/avatica-metrics.jar

%build
install -d target/metrics-classes target/core-classes
find metrics/src/main/java -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/metrics-sources
slf4j=$(xmvn-resolve org.slf4j:slf4j-api)
javac --release 11 -encoding UTF-8 -cp "$slf4j" -d target/metrics-classes @target/metrics-sources
jar --create --file target/avatica-metrics.jar -C target/metrics-classes .
find core/src/main/java target/generated-protobuf -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/core-sources
classpath="target/avatica-metrics.jar:$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind):$(xmvn-resolve com.google.protobuf:protobuf-java):$slf4j"
javac --release 11 -encoding UTF-8 -cp "$classpath" -d target/core-classes @target/core-sources
if [ -d core/src/main/resources ]; then cp -a core/src/main/resources/. target/core-classes/; fi
jar --create --file target/avatica-core.jar -C target/core-classes .

%install
%mvn_install

%check
jar tf target/avatica-metrics.jar | grep -Fx 'org/apache/calcite/avatica/metrics/MetricsSystem.class'
jar tf target/avatica-core.jar | grep -Fx 'org/apache/calcite/avatica/AvaticaConnection.class'
jar tf target/avatica-core.jar | grep -Fx 'org/apache/calcite/avatica/proto/Common.class'
jar tf target/avatica-core.jar | grep -Fx 'META-INF/services/java.sql.Driver'
if jar tf target/avatica-core.jar | grep -q 'AvaticaCommonsHttpClientImpl'; then exit 1; fi

%files -f .mfiles
%license LICENSE
%doc NOTICE README.md

%changelog
%autochangelog
