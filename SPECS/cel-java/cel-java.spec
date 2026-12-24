# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global spec_version 0.25.3

Name:           cel-java
Version:        0.16.0
Release:        %autorelease
Summary:        Common Expression Language runtime for Java
License:        Apache-2.0
URL:            https://cel.dev/
VCS:            git:https://github.com/cel-expr/cel-java.git
#!RemoteAsset:  sha256:331572ff0146726a011e6e80c29bc4a3010f3f0ca4d21df5f5a30dc6654e8c46
Source0:        https://codeload.github.com/cel-expr/cel-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
# Use the schema release selected in MODULE.bazel.
#!RemoteAsset:  sha256:cd1c09d81aa1fc0f2b605db3cc5c4eda58c7b487475a16dad00da8f566e7a5c2
Source1:        https://codeload.github.com/cel-expr/cel-spec/tar.gz/refs/tags/v%{spec_version}#/cel-spec-%{spec_version}.tar.gz
#!RemoteAsset:  sha256:edaf1ec264a11a89ae3f4d917f8d397ee492a8beafab925f8fe86293d3df1ba6
Source2:        https://maven.aliyun.com/repository/central/dev/cel/common/%{version}/common-%{version}.pom
#!RemoteAsset:  sha256:b9fec478a876b94e15ceec98cef6d8b6020539e19f05bdc443cc33f45611cabb
Source3:        https://maven.aliyun.com/repository/central/dev/cel/runtime/%{version}/runtime-%{version}.pom
#!RemoteAsset:  sha256:bec039d613143dc06576b3156c031b859fc3c1a465b3a7c9db51a8c796074b47
Source4:        https://maven.aliyun.com/repository/central/dev/cel/protobuf/%{version}/protobuf-%{version}.pom
Source5:        cel-modules.list
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  protobuf-devel

%description
CEL evaluates portable expressions over structured data. This package
contains the common types, runtime evaluator and Protocol Buffers bindings
used by gRPC xDS.

%prep
%autosetup -a 1
# The Bazel Maven targets split sources from common across three artifacts.
# Materialize those source sets in a separate Maven reactor.
mkdir build
cp -p cel-spec-%{spec_version}/LICENSE LICENSE-spec
while read -r module source file; do
    case "$module" in ''|'#'*) continue ;; esac
    install -Dpm 0644 "$source/src/main/java/$file" "build/$module/src/main/java/$file"
done < %{SOURCE5}
protoc -Icel-spec-%{spec_version}/proto -I%{_includedir} --java_out=build/protobuf/src/main/java \
    cel-spec-%{spec_version}/proto/cel/expr/{syntax,checked}.proto
for module in common runtime protobuf; do
    cp -p "%{_sourcedir}/$module-%{version}.pom" "build/$module/pom.xml"
    %pom_remove_parent "build/$module"
    %pom_add_dep com.google.errorprone:error_prone_annotations:any:provided "build/$module"
    %pom_add_dep com.google.auto.value:auto-value:any:provided "build/$module"
    %pom_add_plugin :maven-compiler-plugin "build/$module" '
      <configuration>
        <annotationProcessors>
          <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
          <annotationProcessor>com.google.auto.value.processor.AutoOneOfProcessor</annotationProcessor>
        </annotationProcessors>
      </configuration>'
done
%pom_add_dep com.google.code.findbugs:jsr305:any:provided build/runtime
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>dev.cel</groupId>
  <artifactId>cel-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>build/common</module>
    <module>build/runtime</module>
    <module>build/protobuf</module>
  </modules>
</project>
EOF
%mvn_package :cel-reactor __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-spec

%changelog
%autochangelog
