# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jackson-modules
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson dataformat and datatype modules
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-dataformats-binary
VCS:            git:https://github.com/FasterXML/jackson-dataformats-binary.git
#!RemoteAsset:  sha256:af4ce80d704aec3d134d86fd07934b7cedf842e8f78671887cdd1216a48a1351
Source0:        %{maven_central_mirror}/com/fasterxml/jackson/dataformat/jackson-dataformat-yaml/%{version}/jackson-dataformat-yaml-%{version}-sources.jar
#!RemoteAsset:  sha256:48a675f0ea340ba294c135a44cdf2c29a193c5c668516969392b11cee95f3123
Source1:        %{maven_central_mirror}/com/fasterxml/jackson/dataformat/jackson-dataformat-csv/%{version}/jackson-dataformat-csv-%{version}-sources.jar
#!RemoteAsset:  sha256:9afb286d3b37c4b1c834817ce7ea814dede5b69d6eee7d696d5eccfe7b4b60f9
Source2:        %{maven_central_mirror}/com/fasterxml/jackson/dataformat/jackson-dataformat-smile/%{version}/jackson-dataformat-smile-%{version}-sources.jar
#!RemoteAsset:  sha256:7fe29fb9c5915e062f32c1f04d08269ee2e6c09990c8c60d524313093bc6f694
Source3:        %{maven_central_mirror}/com/fasterxml/jackson/datatype/jackson-datatype-jsr310/%{version}/jackson-datatype-jsr310-%{version}-sources.jar
#!RemoteAsset:  sha256:124d73595487448ef1ba2a570c91c650b979e99b2111c4c7a266ce84dff3c7e8
Source4:        %{maven_central_mirror}/com/fasterxml/jackson/datatype/jackson-datatype-jdk8/%{version}/jackson-datatype-jdk8-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations) = 2.21
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core) = %{version}
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = %{version}
BuildRequires:  mvn(org.yaml:snakeyaml) = 2.5

%description
Jackson dataformat and datatype modules required by the Flink shaded Jackson
artifact. This package builds the YAML, CSV, Smile, JSR-310, and JDK8 modules
from upstream sources.

%prep
%autosetup -c -T
for pair in \
    'jackson-dataformat-yaml %{SOURCE0}' \
    'jackson-dataformat-csv %{SOURCE1}' \
    'jackson-dataformat-smile %{SOURCE2}' \
    'jackson-datatype-jsr310 %{SOURCE3}' \
    'jackson-datatype-jdk8 %{SOURCE4}'; do
    set -- $pair
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p jackson-dataformat-yaml/META-INF/LICENSE LICENSE
python3 - <<'PYEOF'
def dep(group, artifact, version):
    return '<dependency><groupId>%s</groupId><artifactId>%s</artifactId><version>%s</version></dependency>' % (group, artifact, version)
core = dep('com.fasterxml.jackson.core', 'jackson-core', '%{version}')
ann = dep('com.fasterxml.jackson.core', 'jackson-annotations', '2.21')
db = dep('com.fasterxml.jackson.core', 'jackson-databind', '%{version}')
yaml = dep('org.yaml', 'snakeyaml', '2.5')
versions = {
    'jackson-dataformat-yaml': db + yaml,
    'jackson-dataformat-csv': ann + db,
    'jackson-dataformat-smile': ann + core + db,
    'jackson-datatype-jsr310': ann + core + db,
    'jackson-datatype-jdk8': ann + core + db,
}
for artifact, deps in versions.items():
    with open(artifact + '.pom', 'w') as f:
        f.write('<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.fasterxml.jackson.' + ('dataformat' if 'dataformat' in artifact else 'datatype') + '</groupId><artifactId>' + artifact + '</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies>' + deps + '</dependencies></project>\n')
PYEOF

%build
ann=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations:2.21)
core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core:%{version})
databind=$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind:%{version})
snakeyaml=$(xmvn-resolve org.yaml:snakeyaml:2.5)
basecp="$ann:$core:$databind"
compile_module() {
    module=$1
    cp=$2
    install -d "$module/classes"
    find "$module" -path "$module/classes" -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 21 -encoding UTF-8 -cp "$cp" -d "$module/classes" @"$module/sources"
    cp -a "$module/META-INF" "$module/classes/" 2>/dev/null || true
    jar --create --file "target/$module.jar" -C "$module/classes" .
    %mvn_artifact "$module.pom" "target/$module.jar"
}
install -d target
compile_module jackson-dataformat-yaml "$basecp:$snakeyaml"
compile_module jackson-dataformat-csv "$basecp"
compile_module jackson-dataformat-smile "$basecp"
compile_module jackson-datatype-jsr310 "$basecp"
compile_module jackson-datatype-jdk8 "$basecp"

%install
%mvn_install

%check
jar tf target/jackson-dataformat-yaml.jar | grep -Fx 'com/fasterxml/jackson/dataformat/yaml/YAMLFactory.class'
jar tf target/jackson-dataformat-csv.jar | grep -Fx 'com/fasterxml/jackson/dataformat/csv/CsvMapper.class'
jar tf target/jackson-dataformat-smile.jar | grep -Fx 'com/fasterxml/jackson/dataformat/smile/SmileFactory.class'
jar tf target/jackson-datatype-jsr310.jar | grep -Fx 'com/fasterxml/jackson/datatype/jsr310/JavaTimeModule.class'
jar tf target/jackson-datatype-jdk8.jar | grep -Fx 'com/fasterxml/jackson/datatype/jdk8/Jdk8Module.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
