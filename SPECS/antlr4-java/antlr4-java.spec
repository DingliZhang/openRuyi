# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           antlr4-java
Version:        4.13.1
Release:        %autorelease
Summary:        ANTLR 4 Java runtime and parser generator
License:        BSD-3-Clause
URL:            https://www.antlr.org/
VCS:            git:https://github.com/antlr/antlr4.git
#!RemoteAsset:  sha256:b4353aa5270d5ddedbc59de6fc7bb170c6d8fa6293d37533a304144a18e4b24d
Source0:        %{maven_central_mirror}/org/antlr/antlr-runtime/3.5.3/antlr-runtime-3.5.3-sources.jar
#!RemoteAsset:  sha256:64904f5a5f451c0691abbd20aba8d703df11f9a04ab4e702b8d0ea10d3cf31fc
Source1:        %{maven_central_mirror}/org/antlr/ST4/4.3.4/ST4-4.3.4-sources.jar
#!RemoteAsset:  sha256:0239ef67bc775e654b2f447f3819d3366fb245ddfc623b8b6fd534907472d178
Source2:        %{maven_central_mirror}/org/antlr/antlr4-runtime/%{version}/antlr4-runtime-%{version}-sources.jar
#!RemoteAsset:  sha256:2b87037e8a650f41b2425bf69e4cc30cc842c0615eac1ba1ca2141dd544b1dd6
Source3:        %{maven_central_mirror}/org/abego/treelayout/org.abego.treelayout.core/1.0.3/org.abego.treelayout.core-1.0.3-sources.jar
#!RemoteAsset:  sha256:6652c7a8a025a48238f0aee1f8721aa8a6c1484d572fe02fa936a5e717fe626d
Source4:        %{maven_central_mirror}/org/antlr/antlr4/%{version}/antlr4-%{version}-sources.jar
#!RemoteAsset:  sha256:3db1fb3ee79a4b4f9918fc4d0f6133bf18a3cf787f126cd22f8aa9b862281c0c
Source5:        https://raw.githubusercontent.com/antlr/antlr4/%{version}/LICENSE.txt
#!RemoteAsset:  sha256:e55877af65378d843f2dfc289ff2f18840e2cf648246332b25704f77d4df7ab0
Source6:        %{maven_central_mirror}/org/antlr/antlr/3.5.3/antlr-3.5.3-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.ibm.icu:icu4j) = 77.1

%description
ANTLR 4 Java runtime and parser generator. This package builds the runtime,
StringTemplate, tree layout, and parser generator artifacts needed to generate
the Spark SQL parser from source.

%prep
%autosetup -c -T
for pair in \
    'antlr-runtime %{SOURCE0}' \
    'ST4 %{SOURCE1}' \
    'antlr4-runtime %{SOURCE2}' \
    'treelayout %{SOURCE3}' \
    'antlr4 %{SOURCE4}' \
    'antlr3 %{SOURCE6}'; do
    set -- $pair
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE5} LICENSE
rm -f antlr-runtime/org/antlr/runtime/tree/DOTTreeGenerator.java
python3 - <<'PYEOF'
def write(path, group, artifact, version, deps=''):
    with open(path, 'w') as f:
        f.write('<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>' + group + '</groupId><artifactId>' + artifact + '</artifactId><version>' + version + '</version><packaging>jar</packaging><dependencies>' + deps + '</dependencies></project>\n')
def dep(group, artifact, version):
    return '<dependency><groupId>' + group + '</groupId><artifactId>' + artifact + '</artifactId><version>' + version + '</version></dependency>'
write('antlr-runtime.pom', 'org.antlr', 'antlr-runtime', '3.5.3')
write('ST4.pom', 'org.antlr', 'ST4', '4.3.4', dep('org.antlr', 'antlr-runtime', '3.5.3'))
write('antlr4-runtime.pom', 'org.antlr', 'antlr4-runtime', '%{version}')
write('treelayout.pom', 'org.abego.treelayout', 'org.abego.treelayout.core', '1.0.3')
write('antlr3.pom', 'org.antlr', 'antlr', '3.5.3', dep('org.antlr', 'antlr-runtime', '3.5.3') + dep('org.antlr', 'ST4', '4.3.4'))
write('antlr4.pom', 'org.antlr', 'antlr4', '%{version}', dep('org.antlr', 'antlr4-runtime', '%{version}') + dep('org.antlr', 'antlr-runtime', '3.5.3') + dep('org.antlr', 'ST4', '4.3.4') + dep('org.abego.treelayout', 'org.abego.treelayout.core', '1.0.3') + dep('com.ibm.icu', 'icu4j', '77.1'))
PYEOF

%build
icu=$(xmvn-resolve com.ibm.icu:icu4j:77.1)
compile_module() {
    module=$1
    jarname=$2
    cp=$3
    install -d "$module/classes"
    find "$module" -path "$module/classes" -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 21 -encoding UTF-8 ${cp:+-cp "$cp"} -d "$module/classes" @"$module/sources"
    (cd "$module" && find . -path ./classes -prune -o -type f ! -name '*.java' ! -name sources -print) | while read -r file; do
        install -D -m 0644 "$module/$file" "$module/classes/$file" 2>/dev/null || true
    done
    jar --create --file "target/$jarname.jar" -C "$module/classes" .
}
install -d target
compile_module antlr-runtime antlr-runtime ''
compile_module ST4 ST4 target/antlr-runtime.jar
compile_module antlr4-runtime antlr4-runtime ''
compile_module treelayout treelayout ''
compile_module antlr3 antlr "target/antlr-runtime.jar:target/ST4.jar"
compile_module antlr4 antlr4 "target/antlr-runtime.jar:target/ST4.jar:target/antlr4-runtime.jar:target/treelayout.jar:$icu"
%mvn_artifact antlr-runtime.pom target/antlr-runtime.jar
%mvn_artifact ST4.pom target/ST4.jar
%mvn_artifact antlr4-runtime.pom target/antlr4-runtime.jar
%mvn_artifact treelayout.pom target/treelayout.jar
%mvn_artifact antlr3.pom target/antlr.jar
%mvn_artifact antlr4.pom target/antlr4.jar

%install
%mvn_install

%check
jar tf target/antlr4-runtime.jar | grep -Fx 'org/antlr/v4/runtime/Parser.class'
jar tf target/antlr.jar | grep -Fx 'org/antlr/Tool.class'
jar tf target/antlr4.jar | grep -Fx 'org/antlr/v4/Tool.class'
cat > target/L.g <<'EOF'
lexer grammar L;
A: 'a';
EOF
mkdir target/antlr3-check
java -cp target/antlr.jar:target/antlr-runtime.jar:target/ST4.jar org.antlr.Tool -fo target/antlr3-check target/L.g
test -f target/antlr3-check/L.java
jar tf target/antlr4.jar | grep -F 'org/antlr/v4/tool/templates/codegen/Java/Java.stg'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
