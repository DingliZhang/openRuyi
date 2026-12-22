# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-upickle
Version:        4.4.3
Release:        %autorelease
Summary:        Scala serialization for JSON and MessagePack
License:        MIT
URL:            https://github.com/com-lihaoyi/upickle
VCS:            git:https://github.com/com-lihaoyi/upickle.git
#!RemoteAsset:  sha256:a3b6ed11b7e616046b05a11e0e0f4546d3536f07403d5ff148218109516b460d
Source0:        https://codeload.github.com/com-lihaoyi/upickle/tar.gz/refs/tags/%{version}#/scala-upickle-%{version}.tar.gz
#!RemoteAsset:  sha256:676e243d6be6f278d4118afda1e18c451efde1434c0c175cad39a86ff97d23fe
Source1:        https://maven.aliyun.com/repository/central/com/lihaoyi/upickle-core_2.13/%{version}/upickle-core_2.13-%{version}.pom
#!RemoteAsset:  sha256:1e6490c68b0a04826f7b6ebcbfb4c2daf8dfbb5d9ea7bd9a6105edd4e3087c60
Source2:        https://maven.aliyun.com/repository/central/com/lihaoyi/ujson_2.13/%{version}/ujson_2.13-%{version}.pom
#!RemoteAsset:  sha256:e63cf4653daaafb7609ace40d65f0262b1d4ada5b846934c0e9515be5cba2838
Source3:        https://maven.aliyun.com/repository/central/com/lihaoyi/upack_2.13/%{version}/upack_2.13-%{version}.pom
#!RemoteAsset:  sha256:b3541ca65b6fb164cd5c7ed436ed686d70f56678c78919ff6880073ead967e5e
Source4:        https://maven.aliyun.com/repository/central/com/lihaoyi/upickle-implicits_2.13/%{version}/upickle-implicits_2.13-%{version}.pom
#!RemoteAsset:  sha256:a320ba7947fe8b2716d8042e93c476c78ec8ca9d5e7b4ba20b38940b600293bf
Source5:        https://maven.aliyun.com/repository/central/com/lihaoyi/upickle_2.13/%{version}/upickle_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.lihaoyi:geny_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
uPickle supplies readers, writers and compile-time derivation for Scala
values. It includes the uJson and uPack codecs for JSON and MessagePack.

%prep
%autosetup -n upickle-%{version}
mkdir -p core-jvm/src/main/scala
cp -p %{SOURCE1} core-jvm/pom.xml
mkdir -p ujson-jvm/src/main/scala
cp -p %{SOURCE2} ujson-jvm/pom.xml
mkdir -p upack-jvm/src/main/scala
cp -p %{SOURCE3} upack-jvm/pom.xml
mkdir -p implicits-jvm/src/main/scala
cp -p %{SOURCE4} implicits-jvm/pom.xml
mkdir -p upickle-jvm/src/main/scala
cp -p %{SOURCE5} upickle-jvm/pom.xml
cp -a upickle/core/src/. core-jvm/src/main/scala/
cp -a upickle/core/src-2.13+/. core-jvm/src/main/scala/
cp -a ujson/src/. ujson-jvm/src/main/scala/
cp -a ujson/src-jvm/. ujson-jvm/src/main/scala/
cp -a upack/src/. upack-jvm/src/main/scala/
cp -a upickle/implicits/src/. implicits-jvm/src/main/scala/
cp -a upickle/src/. upickle-jvm/src/main/scala/
cp -a upickle/src-jvm/. upickle-jvm/src/main/scala/

# Keep the platform-specific Readers.scala and Writers.scala next to the shared sources.
cp -a upickle/implicits/src-2 implicits-jvm/src/main/scala/

# Acyclic is a build-time source graph check.
%pom_xpath_remove "pom:dependency[starts-with(pom:artifactId,'acyclic_')]" implicits-jvm upickle-jvm
sed -i '/^import acyclic.file$/d' implicits-jvm/src/main/scala/src-2/upickle/implicits/internal/Macros*.scala

# Expand the Char and Byte templates selected by CommonPublishModule.
for type in Char Byte; do
    for template in upickle/core/templates/*.scala ujson/templates/*.scala ujson/templates-jvm/*.java; do
        case "$template" in
            upickle/*) output=core-jvm/src/main/scala ;;
            *.java)    output=ujson-jvm/src/main/java/ujson ;;
            *)         output=ujson-jvm/src/main/scala ;;
        esac
        mkdir -p "$output"
        name=${template##*/}
        sed "s/Elem/$type/g;s/elem/${type,}/g" "$template" > "$output/${name/Elem/$type}"
    done
done
mv ujson-jvm/src/main/scala/ujson/MathUtils.java ujson-jvm/src/main/java/ujson/
sed '/^package /,$d' ujson/src-jvm/ujson/MathUtils.java > LICENSE-Schubfach

# Generate tuple readers and writers from the upstream Mill definition.
sed -n '/^        val tuples = (1 to 22)/,/^      """)$/p' build.mill | \
    sed 's/os.write(file, /print(/' > Generate.scala
scala Generate.scala > implicits-jvm/src/main/scala/Generated.scala

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.lihaoyi</groupId>
  <artifactId>scala-upickle-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>core-jvm</module>
    <module>ujson-jvm</module>
    <module>upack-jvm</module>
    <module>implicits-jvm</module>
    <module>upickle-jvm</module>
  </modules>
</project>
EOF
%mvn_package :scala-upickle-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in core-jvm ujson-jvm upack-jvm implicits-jvm upickle-jvm; do
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode></configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%files -f .mfiles
%doc readme.md
%license LICENSE LICENSE-Schubfach

%changelog
%autochangelog
