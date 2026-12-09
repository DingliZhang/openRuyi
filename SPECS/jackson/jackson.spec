# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jackson
Version:        2.21.2
Release:        %autorelease
Summary:        Jackson JSON processor core artifacts
License:        Apache-2.0 AND BSD-2-Clause AND MIT
URL:            https://github.com/FasterXML/jackson
VCS:            git:https://github.com/FasterXML/jackson-core.git
#!RemoteAsset:  sha256:71fe6323d91b16d5d1007fd1e1533fa06bb369abde74f68a42a68c0f8f061a8b
Source0:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-annotations/2.21/jackson-annotations-2.21-sources.jar
Source1:        jackson-annotations.pom
#!RemoteAsset:  sha256:f756a72f5a8a0b53c7c80ee7425de4d29f46d03c6f9350549b28d182a6ee7ca9
Source2:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-core/%{version}/jackson-core-%{version}-sources.jar
Source3:        jackson-core.pom
#!RemoteAsset:  sha256:f2804ae5ec27efe04f3648f5d7fd6856d8b5b562f7a43c532e4c9ef4242a4d94
Source4:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-databind/%{version}/jackson-databind-%{version}-sources.jar
Source5:        jackson-databind.pom
#!RemoteAsset:  sha256:bc6c549e632927bb9d8a0ada20c8467b5007d3b797c7f5db03a9b60d1de59be3
Source6:        %{maven_central_mirror}/com/fasterxml/jackson/jackson-bom/%{version}/jackson-bom-%{version}.pom
#!RemoteAsset:  sha256:6e8815541cf5123e1dac460946227f1bbb109e0570bbbc4c6a50067bd94b2c38
Source7:        %{maven_central_mirror}/ch/randelshofer/fastdoubleparser/2.0.1/fastdoubleparser-2.0.1-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Jackson is a high-performance JSON processor for Java. This package builds
jackson-annotations, jackson-core, and jackson-databind from upstream sources.

%prep
%autosetup -c -T
for module in jackson-annotations jackson-core jackson-databind fastdoubleparser; do
    install -d "$module"
done
unzip -q %{SOURCE0} -d jackson-annotations
unzip -q %{SOURCE2} -d jackson-core
unzip -q %{SOURCE4} -d jackson-databind
unzip -q %{SOURCE7} -d fastdoubleparser
cp -p jackson-core/META-INF/LICENSE LICENSE
cp -p jackson-core/META-INF/bigint-BSD-LICENSE BSD-LICENSE
cp -p fastdoubleparser/META-INF/LICENSE FASTDOUBLEPARSER-LICENSE
cp -p %{SOURCE6} jackson-bom.pom
%pom_remove_parent jackson-bom.pom
sed -i 's|<artifactId>jackson-bom</artifactId>|<groupId>com.fasterxml.jackson</groupId>\n  <artifactId>jackson-bom</artifactId>|' jackson-bom.pom

%build
build_module() {
    module="$1"
    shift
    install -d "$module/classes"
    find "$module" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 21 -encoding UTF-8 "$@" -d "$module/classes" @"$module/sources"
    cp -a "$module/META-INF" "$module/classes/"
    jar --create --file "target/$module.jar" -C "$module/classes" .
}
install -d target
build_module fastdoubleparser
build_module jackson-annotations
build_module jackson-core -cp target/fastdoubleparser.jar
build_module jackson-databind -cp target/jackson-annotations.jar:target/jackson-core.jar:target/fastdoubleparser.jar
cat > fastdoubleparser.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>ch.randelshofer</groupId><artifactId>fastdoubleparser</artifactId><version>2.0.1</version><packaging>jar</packaging></project>
POM
%mvn_artifact fastdoubleparser.pom target/fastdoubleparser.jar
%mvn_artifact %{SOURCE1} target/jackson-annotations.jar
%mvn_artifact %{SOURCE3} target/jackson-core.jar
%mvn_artifact %{SOURCE5} target/jackson-databind.jar
%mvn_artifact -Dtype=pom jackson-bom.pom

%install
%mvn_install

%check
jar tf target/jackson-core.jar | grep -Fx 'com/fasterxml/jackson/core/JsonFactory.class'
jar tf target/jackson-databind.jar | grep -Fx 'com/fasterxml/jackson/databind/ObjectMapper.class'
jar tf target/jackson-core.jar | grep -Fx 'com/fasterxml/jackson/core/StreamReadConstraints.class'
jar tf target/fastdoubleparser.jar | grep -Fx 'ch/randelshofer/fastdoubleparser/JavaDoubleParser.class'

%files -f .mfiles
%license LICENSE BSD-LICENSE FASTDOUBLEPARSER-LICENSE

%changelog
%autochangelog
