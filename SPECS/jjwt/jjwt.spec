# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jjwt
Version:        0.12.6
Release:        %autorelease
Summary:        Java JSON Web Token implementation
License:        Apache-2.0
URL:            https://github.com/jwtk/jjwt
VCS:            git:https://github.com/jwtk/jjwt.git
#!RemoteAsset:  sha256:9939442e79cfc4ad90b1177b09d13e127ff27040e7085987dbe70df14d4dce19
Source0:        %{maven_central_mirror}/io/jsonwebtoken/jjwt-api/%{version}/jjwt-api-%{version}-sources.jar
#!RemoteAsset:  sha256:1fe284128cfea3ed326321c0a214cdd66a8833085edb3ebbc671c42c0130c1d6
Source1:        %{maven_central_mirror}/io/jsonwebtoken/jjwt-impl/%{version}/jjwt-impl-%{version}-sources.jar
#!RemoteAsset:  sha256:ea6cfb53da9482eb1e61562ce05628dc8811e0fcba1004f13c22f096d6e420fa
Source2:        %{maven_central_mirror}/io/jsonwebtoken/jjwt-jackson/%{version}/jjwt-jackson-%{version}-sources.jar
Source3:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = 2.21.2
%description
Java JSON Web Token API, implementation, and Jackson serializer used by
Apache Spark authentication filters.
%prep
%autosetup -c -T
for pair in 'api %{SOURCE0}' 'impl %{SOURCE1}' 'jackson %{SOURCE2}';do set -- $pair;install -d "$1-src";(cd "$1-src" && unzip -q "$2");done
cp -p %{SOURCE3} LICENSE
make_pom(){ cat > "jjwt-$1.pom" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>io.jsonwebtoken</groupId><artifactId>jjwt-$1</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies>$2</dependencies></project>
POM
}
api='<dependency><groupId>io.jsonwebtoken</groupId><artifactId>jjwt-api</artifactId><version>%{version}</version></dependency>'
jackson='<dependency><groupId>com.fasterxml.jackson.core</groupId><artifactId>jackson-databind</artifactId><version>2.21.2</version></dependency>'
make_pom api ''
make_pom impl "$api"
make_pom jackson "$api$jackson"
%build
jackson_databind=$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind:2.21.2)
jackson_core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core:2.21.2)
jackson_annotations=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations:2.21)
compile_one(){ module=$1;shift;install -d "target/$module-classes";find "$module-src" -type f -name '*.java'|LC_ALL=C sort > "target/$module-sources";javac --release 11 -encoding UTF-8 -cp "$*" -d "target/$module-classes" @"target/$module-sources";if test -d "$module-src/META-INF/services";then cp -a "$module-src/META-INF" "target/$module-classes/";fi;jar --create --file "target/jjwt-$module.jar" -C "target/$module-classes" .;}
python3 - <<'PYJJWTJACKSON21'
p = 'jackson-src/io/jsonwebtoken/jackson/io/JacksonDeserializer.java'
s = open(p).read()
s = s.replace('import com.fasterxml.jackson.databind.DeserializationContext;', 'import com.fasterxml.jackson.databind.DeserializationContext;\nimport com.fasterxml.jackson.databind.JavaType;')
s = s.replace('super(null, null);', 'super((JavaType) null, (JavaType) null);')
open(p, 'w').write(s)
PYJJWTJACKSON21
compile_one api
compile_one impl target/jjwt-api.jar
compile_one jackson target/jjwt-api.jar:$jackson_databind:$jackson_core:$jackson_annotations
%mvn_artifact jjwt-api.pom target/jjwt-api.jar
%mvn_artifact jjwt-impl.pom target/jjwt-impl.jar
%mvn_artifact jjwt-jackson.pom target/jjwt-jackson.jar
%install
%mvn_install
%check
jar tf target/jjwt-api.jar | grep -Fx 'io/jsonwebtoken/Jwts.class'
jar tf target/jjwt-impl.jar | grep -Fx 'META-INF/services/io.jsonwebtoken.CompressionCodec'
jar tf target/jjwt-jackson.jar | grep -Fx 'META-INF/services/io.jsonwebtoken.io.Serializer'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
