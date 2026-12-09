# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jackson
Version:        2.14.3
Release:        %autorelease
Summary:        Jackson JSON processor core artifacts
License:        Apache-2.0 AND BSD-2-Clause
URL:            https://github.com/FasterXML/jackson
VCS:            git:https://github.com/FasterXML/jackson-core.git
#!RemoteAsset:  sha256:e6f7f659bb4abd9be1fe2f259f95a2340744aff373eb34c134d6e2210bdc300d
Source0:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-annotations/%{version}/jackson-annotations-%{version}-sources.jar
#!RemoteAsset:  sha256:0dbd47bbf3bff518db60bc5333c5d0e4439cf5f07d1d8a439ae0e0dede8ec85d
Source1:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-annotations/%{version}/jackson-annotations-%{version}.pom
#!RemoteAsset:  sha256:3ee18051ff11ca9e0fd203bb163f2322c09573c76b6c1b13e2bd1031fb6f962a
Source2:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-core/%{version}/jackson-core-%{version}-sources.jar
#!RemoteAsset:  sha256:2e5668cce9f07cae116522e91eca12a87825f07a771c407aa0a915dc4a9200d0
Source3:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-core/%{version}/jackson-core-%{version}.pom
#!RemoteAsset:  sha256:f9f6c8dd8b543c02eefc5844d068d90ff070ab913115be5df704b99b1988264b
Source4:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-databind/%{version}/jackson-databind-%{version}-sources.jar
#!RemoteAsset:  sha256:676d37ef88cf9b8c01a3830dc1115de5ac1fee4e02a715e8e7d52ea37b12daa1
Source5:        %{maven_central_mirror}/com/fasterxml/jackson/core/jackson-databind/%{version}/jackson-databind-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Jackson is a high-performance JSON processor for Java. This package builds
jackson-annotations, jackson-core, and jackson-databind from upstream sources.

%prep
%autosetup -c -T
for module in jackson-annotations jackson-core jackson-databind; do
    install -d "$module"
done
unzip -q %{SOURCE0} -d jackson-annotations
unzip -q %{SOURCE2} -d jackson-core
unzip -q %{SOURCE4} -d jackson-databind
cp -p jackson-core/META-INF/LICENSE LICENSE
cp -p jackson-core/META-INF/bigint-BSD-LICENSE BSD-LICENSE

%build
build_module() {
    module="$1"
    shift
    install -d "$module/classes"
    find "$module/com" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 8 -encoding UTF-8 "$@" -d "$module/classes" @"$module/sources"
    cp -a "$module/META-INF" "$module/classes/"
    jar --create --file "target/$module.jar" -C "$module/classes" .
}
install -d target
build_module jackson-annotations
build_module jackson-core
build_module jackson-databind -cp target/jackson-annotations.jar:target/jackson-core.jar
%mvn_artifact %{SOURCE1} target/jackson-annotations.jar
%mvn_artifact %{SOURCE3} target/jackson-core.jar
%mvn_artifact %{SOURCE5} target/jackson-databind.jar

%install
%mvn_install

%check
jar tf target/jackson-core.jar | grep -Fx 'com/fasterxml/jackson/core/JsonFactory.class'
jar tf target/jackson-databind.jar | grep -Fx 'com/fasterxml/jackson/databind/ObjectMapper.class'

%files -f .mfiles
%license LICENSE BSD-LICENSE

%changelog
%autochangelog
