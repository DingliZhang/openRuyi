# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           calcite-java-deps
Version:        1.33.0
Release:        %autorelease
Summary:        Source-built Java libraries required by Apache Calcite
License:        Apache-2.0 AND BSD-3-Clause AND MIT AND EPL-2.0 AND EDL-1.0 AND LGPL-2.1-or-later
URL:            https://calcite.apache.org/
#!RemoteAsset:  sha256:277a7a4315412817beb6655b324dc7276621e95ebff00b8bf65e17a27b685e2d
Source0:        %{maven_central_mirror}/org/apiguardian/apiguardian-api/1.1.2/apiguardian-api-1.1.2-sources.jar
#!RemoteAsset:  sha256:fd99a45195ed893803624d1030387056a96601013f5e61ccabd79abb4ddfa876
Source1:        %{maven_central_mirror}/org/checkerframework/checker-qual/3.12.0/checker-qual-3.12.0-sources.jar
#!RemoteAsset:  sha256:95d114a852b313891e52fe7f5b2a7fc91201194270aac027f1c73968e216513d
Source2:        %{maven_central_mirror}/org/locationtech/jts/jts-core/1.19.0/jts-core-1.19.0-sources.jar
#!RemoteAsset:  sha256:c367d87dc525a5d9b85e2751e3b0e14ea018165b45aef3d2642c857d49f53804
Source3:        %{maven_central_mirror}/org/locationtech/jts/io/jts-io-common/1.19.0/jts-io-common-1.19.0-sources.jar
#!RemoteAsset:  sha256:2715b44e6e254e04a4ec90c5ce659299817f681d6f9866d58861a66198305bfa
Source4:        %{maven_central_mirror}/org/locationtech/proj4j/proj4j/1.2.2/proj4j-1.2.2-sources.jar
#!RemoteAsset:  sha256:26960e02aeb64dc06ada259495ad2a553dd53ded9aaf6a84c3f5974a56ce24d6
Source5:        %{maven_central_mirror}/com/googlecode/json-simple/json-simple/1.1.1/json-simple-1.1.1-sources.jar
#!RemoteAsset:  sha256:5ceb3d0b41a8eb8b416f28778b27c0e290143b6dc29d887b1cf40e2c0727f096
Source6:        %{maven_central_mirror}/org/ow2/asm/asm/9.3/asm-9.3-sources.jar
#!RemoteAsset:  sha256:4b6022d773826980f124e7a2aed243cea6541238bc1bed785e2ce86076567f50
Source7:        %{maven_central_mirror}/net/minidev/accessors-smart/2.4.9/accessors-smart-2.4.9-sources.jar
#!RemoteAsset:  sha256:e2ece85df4e5489cf5644fd826d2875527a405233b02496b7520d871755f395d
Source8:        %{maven_central_mirror}/net/minidev/json-smart/2.4.10/json-smart-2.4.10-sources.jar
#!RemoteAsset:  sha256:5ffc419f7471a7e2c8eb047bf2665396c748b6174268a7cb2a419447dd78baca
Source9:        %{maven_central_mirror}/com/jayway/jsonpath/json-path/2.7.0/json-path-2.7.0-sources.jar
#!RemoteAsset:  sha256:2ee170ed7c79d122d12ca30a06424096b085f1a323d264755498b042f8733be6
Source10:       %{maven_central_mirror}/net/hydromatic/aggdesigner-algorithm/6.0/aggdesigner-algorithm-6.0-sources.jar
#!RemoteAsset:  sha256:3052de85f134d30120f762a062784cf96bcce3ef907a590abe800a3ea0f48ab4
Source11:       %{maven_central_mirror}/com/google/uzaygezen/uzaygezen-core/0.2/uzaygezen-core-0.2-sources.jar
#!RemoteAsset:  sha256:4f4f79b38f4ebe206ba213ce6a1de248ca6fa9b8abfb0fc79de48ac0e714bf6a
Source12:       %{maven_central_mirror}/org/codehaus/janino/janino/3.1.12/janino-3.1.12-sources.jar
#!RemoteAsset:  sha256:894638a7d9d056dc07abf1390169fb8f515dbb74fda66447424c4a921d21eb11
Source13:       %{maven_central_mirror}/org/codehaus/janino/commons-compiler/3.1.12/commons-compiler-3.1.12-sources.jar
Source100:      LICENSE-Apache-2.0
Source101:      LICENSE-MIT
Source102:      LICENSE-BSD-3-Clause
Source103:      LICENSE-LGPL-2.1-or-later
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-lang)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Small Java libraries needed to compile Apache Calcite core. They are
built together because several artifacts form a compact compile-time
closure. Optional provider integrations unavailable in openRuyi are
omitted; Jackson and json-smart JSON-path providers are retained.

%prep
%autosetup -c -T
for spec in \
    'apiguardian %{SOURCE0}' 'checker %{SOURCE1}' 'jts %{SOURCE2}' \
    'jtsio %{SOURCE3}' 'proj4j %{SOURCE4}' 'jsonsimple %{SOURCE5}' \
    'asm %{SOURCE6}' 'accessors %{SOURCE7}' 'jsonsmart %{SOURCE8}' \
    'jsonpath %{SOURCE9}' 'agg %{SOURCE10}' 'uzay %{SOURCE11}' \
    'janino %{SOURCE12}' 'commonscompiler %{SOURCE13}'; do
    set -- $spec
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE100} LICENSE-Apache-2.0
cp -p %{SOURCE101} LICENSE-MIT
cp -p %{SOURCE102} LICENSE-BSD-3-Clause
cp -p %{SOURCE103} LICENSE-LGPL-2.1-or-later
# Remove provider integrations whose optional third-party libraries are
# not part of the bootstrap repository. Jackson providers are retained.
rm -f jsonpath/com/jayway/jsonpath/spi/json/GsonJsonProvider.java \
    jsonpath/com/jayway/jsonpath/spi/json/JakartaJsonProvider.java \
    jsonpath/com/jayway/jsonpath/spi/json/JettisonProvider.java \
    jsonpath/com/jayway/jsonpath/spi/json/JsonOrgJsonProvider.java \
    jsonpath/com/jayway/jsonpath/spi/json/TapestryJsonProvider.java \
    jsonpath/com/jayway/jsonpath/spi/mapper/GsonMappingProvider.java \
    jsonpath/com/jayway/jsonpath/spi/mapper/JakartaMappingProvider.java \
    jsonpath/com/jayway/jsonpath/spi/mapper/JsonOrgMappingProvider.java \
    jsonpath/com/jayway/jsonpath/spi/mapper/TapestryMappingProvider.java \
    janino/org/codehaus/janino/AntCompilerAdapter.java
sed -i '/import com.google.gson.Gson;/d;/import com.google.gson.GsonBuilder;/d' \
    jsonpath/com/jayway/jsonpath/internal/function/text/Length.java
python3 - <<'PYCALCITEDEPSPOMS'
from pathlib import Path
artifacts = {
 'apiguardian': ('org.apiguardian','apiguardian-api','1.1.2'),
 'checker': ('org.checkerframework','checker-qual','3.12.0'),
 'jts': ('org.locationtech.jts','jts-core','1.19.0'),
 'jtsio': ('org.locationtech.jts.io','jts-io-common','1.19.0'),
 'proj4j': ('org.locationtech.proj4j','proj4j','1.2.2'),
 'jsonsimple': ('com.googlecode.json-simple','json-simple','1.1.1'),
 'asm': ('org.ow2.asm','asm','9.3'),
 'accessors': ('net.minidev','accessors-smart','2.4.9'),
 'jsonsmart': ('net.minidev','json-smart','2.4.10'),
 'jsonpath': ('com.jayway.jsonpath','json-path','2.7.0'),
 'agg': ('net.hydromatic','aggdesigner-algorithm','6.0'),
 'uzay': ('com.google.uzaygezen','uzaygezen-core','0.2'),
 'janino': ('org.codehaus.janino','janino','3.1.12'),
 'commonscompiler': ('org.codehaus.janino','commons-compiler','3.1.12'),
}
for name, (group, artifact, version) in artifacts.items():
    Path(name + '.pom').write_text(
        '<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>'
        + '<groupId>' + group + '</groupId><artifactId>' + artifact + '</artifactId>'
        + '<version>' + version + '</version><packaging>jar</packaging></project>\n')
PYCALCITEDEPSPOMS
for a in apiguardian checker jts jtsio proj4j jsonsimple asm accessors jsonsmart jsonpath agg uzay janino commonscompiler;do
    %mvn_artifact "$a.pom" "target/$a.jar"
done

%build
compile() {
    name=$1
    classpath=$2
    install -d "target/$name-classes"
    find "$name" -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > "target/$name-sources"
    javac --release 8 -encoding UTF-8 -cp "$classpath" -d "target/$name-classes" @"target/$name-sources"
    jar --create --file "target/$name.jar" -C "target/$name-classes" .
}
jackson_cp="$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind)"
slf4j=$(xmvn-resolve org.slf4j:slf4j-api)
compile apiguardian ''
compile checker ''
compile jts ''
compile jsonsimple ''
compile jtsio 'target/jts.jar:target/jsonsimple.jar'
compile proj4j ''
compile asm ''
compile accessors 'target/asm.jar'
compile jsonsmart 'target/asm.jar:target/accessors.jar'
compile jsonpath "target/jsonsmart.jar:target/accessors.jar:target/asm.jar:$jackson_cp:$slf4j"
compile agg "$(xmvn-resolve org.apache.commons:commons-lang):$(xmvn-resolve commons-logging:commons-logging)"
compile uzay "$(xmvn-resolve com.google.guava:guava):$(xmvn-resolve org.apache.commons:commons-lang3)"
compile commonscompiler ''
compile janino 'target/commonscompiler.jar'

%install
%mvn_install

%check
jar tf target/apiguardian.jar | grep -Fx 'org/apiguardian/api/API.class'
jar tf target/checker.jar | grep -Fx 'org/checkerframework/checker/nullness/qual/Nullable.class'
jar tf target/jts.jar | grep -Fx 'org/locationtech/jts/geom/Geometry.class'
jar tf target/jtsio.jar | grep -Fx 'org/locationtech/jts/io/geojson/GeoJsonReader.class'
jar tf target/proj4j.jar | grep -Fx 'org/locationtech/proj4j/CoordinateReferenceSystem.class'
jar tf target/asm.jar | grep -Fx 'org/objectweb/asm/ClassWriter.class'
jar tf target/jsonsmart.jar | grep -Fx 'net/minidev/json/JSONObject.class'
jar tf target/jsonpath.jar | grep -Fx 'com/jayway/jsonpath/JsonPath.class'
jar tf target/jsonpath.jar | grep -Fx 'com/jayway/jsonpath/spi/json/JacksonJsonProvider.class'
jar tf target/agg.jar | grep -q '^net/hydromatic/aggdesigner/algorithm/'
jar tf target/uzay.jar | grep -q '^com/google/uzaygezen/core/'
jar tf target/janino.jar | grep -Fx 'org/codehaus/janino/Compiler.class'
jar tf target/commonscompiler.jar | grep -Fx 'org/codehaus/commons/compiler/CompilerFactoryFactory.class'

%files -f .mfiles
%license LICENSE-Apache-2.0 LICENSE-MIT LICENSE-BSD-3-Clause LICENSE-LGPL-2.1-or-later

%changelog
%autochangelog
