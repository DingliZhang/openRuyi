# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           esri-geometry-api
Version:        2.2.4
Release:        %autorelease
Summary:        Esri geometry library for Java
License:        Apache-2.0
URL:            https://github.com/Esri/geometry-api-java
VCS:            git:https://github.com/Esri/geometry-api-java.git
#!RemoteAsset:  sha256:c7a35e818a032c689cea3fa143d8eac79150fd61cb8b31732c27c13d2e711f77
Source0:        %{maven_central_mirror}/com/esri/geometry/esri-geometry-api/%{version}/esri-geometry-api-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  gzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)

%description
The Esri geometry API provides computational geometry types and operators used
by Hive's optional ESRI/GeoJSON serde and input formats.

The JDK 25 build replaces sun.misc.Unsafe array-layout constants in SizeOf
with fixed compressed-oops HotSpot layout values. SizeOf uses those values
only for memory-use estimates and never accesses memory through Unsafe.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
for f in com/esri/core/geometry/*.java.gz; do
    [ ! -f "$f" ] || gzip -dc "$f" > "${f%.gz}"
done
python3 - <<'PYESRISIZEOF'
from pathlib import Path
p = Path('com/esri/core/geometry/SizeOf.java')
lines = p.read_text().splitlines(True)
s = ''.join(line for line in lines if not line.startswith('import static sun.misc.Unsafe.'))
needle = 'public final class SizeOf {\n'
replacement = '''public final class SizeOf {
\tprivate static final int ARRAY_BYTE_BASE_OFFSET = 16;
\tprivate static final int ARRAY_BYTE_INDEX_SCALE = 1;
\tprivate static final int ARRAY_SHORT_BASE_OFFSET = 16;
\tprivate static final int ARRAY_SHORT_INDEX_SCALE = 2;
\tprivate static final int ARRAY_CHAR_BASE_OFFSET = 16;
\tprivate static final int ARRAY_CHAR_INDEX_SCALE = 2;
\tprivate static final int ARRAY_INT_BASE_OFFSET = 16;
\tprivate static final int ARRAY_INT_INDEX_SCALE = 4;
\tprivate static final int ARRAY_LONG_BASE_OFFSET = 16;
\tprivate static final int ARRAY_LONG_INDEX_SCALE = 8;
\tprivate static final int ARRAY_FLOAT_BASE_OFFSET = 16;
\tprivate static final int ARRAY_FLOAT_INDEX_SCALE = 4;
\tprivate static final int ARRAY_DOUBLE_BASE_OFFSET = 16;
\tprivate static final int ARRAY_DOUBLE_INDEX_SCALE = 8;
\tprivate static final int ARRAY_OBJECT_BASE_OFFSET = 16;
\tprivate static final int ARRAY_OBJECT_INDEX_SCALE = 4;
'''
assert needle in s, 'SizeOf class declaration not found'
s = s.replace(needle, replacement, 1)
assert 'import static sun.misc' not in s
p.write_text(s)
PYESRISIZEOF
cat > esri-geometry-api.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.esri.geometry</groupId>
  <artifactId>esri-geometry-api</artifactId>
  <version>2.2.4</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-core</artifactId><version>2.21.2</version></dependency>
  </dependencies>
</project>
POM

%build
jackson=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core)
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$jackson" -d target/classes @target/sources
find com -type f ! -name '*.java' ! -name '*.java.gz' | while read -r resource; do
    install -Dpm 0644 "$resource" "target/classes/$resource"
done
jar --create --file target/esri-geometry-api.jar -C target/classes .
%mvn_artifact esri-geometry-api.pom target/esri-geometry-api.jar

%install
%mvn_install

%check
jar tf target/esri-geometry-api.jar | grep -Fx 'com/esri/core/geometry/GeometryEngine.class'
jar tf target/esri-geometry-api.jar | grep -Fx 'com/esri/core/geometry/Point3D.class'
jar tf target/esri-geometry-api.jar | grep -Fx 'com/esri/core/geometry/new_to_old_wkid.txt'
cat > target/TestGeometry.java <<'EOF_TEST'
import com.esri.core.geometry.Geometry;
import com.esri.core.geometry.GeometryEngine;
public class TestGeometry {
  public static void main(String[] args) {
    Geometry geometry = GeometryEngine.geometryFromWkt("POINT (1 2)", 0, Geometry.Type.Point);
    if (geometry == null || geometry.isEmpty()) throw new AssertionError("WKT import failed");
  }
}
EOF_TEST
jackson=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core)
javac -cp "target/esri-geometry-api.jar:$jackson" -d target target/TestGeometry.java
java -cp "target:target/esri-geometry-api.jar:$jackson" TestGeometry

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
