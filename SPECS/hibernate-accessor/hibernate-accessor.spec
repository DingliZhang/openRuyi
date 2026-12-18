# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hibernate-accessor
Version:        0.1.0
Release:        %autorelease
Summary:        Property and constructor access for Hibernate
License:        Apache-2.0
URL:            https://github.com/hibernate/hibernate-accessor
VCS:            git:https://github.com/hibernate/hibernate-accessor.git
#!RemoteAsset:  sha256:5466a29e6b216310974828a2e97a22336244035afd495785aa2f9ac86e6a8574
Source0:        https://codeload.github.com/hibernate/hibernate-accessor/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:894bf0d8f016ff11ea2ba8e4945fcaec25f6bc588199b0bdc306e141d5622076
Source1:        https://maven.aliyun.com/repository/central/org/hibernate/accessor/hibernate-accessor/%{version}/hibernate-accessor-%{version}.pom
#!RemoteAsset:  sha256:de2a1bf15bab0cce7bfe23d042a069d52af8142b259377a80ba56107339e97d3
Source2:        https://maven.aliyun.com/repository/central/org/hibernate/accessor/hibernate-accessor-asm/%{version}/hibernate-accessor-asm-%{version}.pom
#!RemoteAsset:  sha256:43e71354394e001aab3395000ba04a66483d38d59fd0b90939ea1c6982b74ef6
Source3:        https://maven.aliyun.com/repository/central/org/hibernate/accessor/hibernate-accessor-bytebuddy/%{version}/hibernate-accessor-bytebuddy-%{version}.pom
#!RemoteAsset:  sha256:46a33da32de01385464d803e5d8e6ed5606964723986d6ae6dea296b7c50453a
Source4:        https://maven.aliyun.com/repository/central/org/hibernate/accessor/hibernate-accessor-bom/%{version}/hibernate-accessor-bom-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye.classfile:jdk-classfile-backport)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
Hibernate Accessor provides a common API for reading and writing Java
properties and constructing objects. The library includes Class-File
API, ASM and Byte Buddy implementations.

%prep
%autosetup
cp -p %{SOURCE1} hibernate-accessor/pom.xml
cp -p %{SOURCE2} hibernate-accessor-asm/pom.xml
cp -p %{SOURCE3} hibernate-accessor-bytebuddy/pom.xml
cp -p %{SOURCE4} hibernate-accessor-bom/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.hibernate.accessor</groupId>
  <artifactId>hibernate-accessor-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>hibernate-accessor-bom</module>
    <module>hibernate-accessor</module>
    <module>hibernate-accessor-asm</module>
    <module>hibernate-accessor-bytebuddy</module>
  </modules>
</project>
EOF
%mvn_package :hibernate-accessor-reactor __noinstall

# Gradle publishes the implementation logging dependency at runtime scope.
%pom_xpath_set "pom:dependency[pom:artifactId='jboss-logging']/pom:scope" compile \
    hibernate-accessor hibernate-accessor-asm hibernate-accessor-bytebuddy
%pom_add_dep io.smallrye.classfile:jdk-classfile-backport:any:provided hibernate-accessor
%pom_add_dep org.jboss.logging:jboss-logging-annotations:any:provided hibernate-accessor

# Reproduce the two source transformations in the upstream Gradle modules.
cd hibernate-accessor
cp -a src/classfile/java/. src/main/java/
cp -a src/classfile/java src/main/java24
find src/main/java24 -name '*.java' -exec sed -i 's/io\.smallrye\.classfile/java.lang.classfile/g' {} +
cd ..
cp -a hibernate-accessor-asm/src/shared/java/. hibernate-accessor-asm/src/main/java/
while IFS= read -r source; do
    target=$(echo "$source" | sed -E 's/-asm\/src\/shared/-bytebuddy\/src\/main/;s,/accessor/asm/,/accessor/bytebuddy/,;s/Asm([A-Z])/ByteBuddy\1/g')
    mkdir -p "$(dirname "$target")"
    sed -E -e 's/org\.objectweb\.asm/net.bytebuddy.jar.asm/g' \
        -e 's,org/hibernate/accessor/asm/,org/hibernate/accessor/bytebuddy/,g' \
        -e 's/org\.hibernate\.accessor\.asm/org.hibernate.accessor.bytebuddy/g' \
        -e 's/Asm([A-Z])/ByteBuddy\1/g' \
        -e "s/standalone ASM/ByteBuddy's shaded ASM/g;s/ ASM / ByteBuddy /g" "$source" > "$target"
done < <(find hibernate-accessor-asm/src/shared/java -name '*.java')

%pom_add_plugin :maven-compiler-plugin hibernate-accessor '
    <configuration>
        <annotationProcessorPaths>
            <path>
                <groupId>org.jboss.logging</groupId>
                <artifactId>jboss-logging-processor</artifactId>
                <version>any</version>
            </path>
        </annotationProcessorPaths>
        <annotationProcessors>
            <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
        </annotationProcessors>
    </configuration>
    <executions>
        <execution>
            <id>java24</id>
            <goals><goal>compile</goal></goals>
            <configuration>
                <release>24</release>
                <multiReleaseOutput>true</multiReleaseOutput>
                <compileSourceRoots>
                    <compileSourceRoot>${project.basedir}/src/main/java24</compileSourceRoot>
                </compileSourceRoots>
            </configuration>
        </execution>
    </executions>'
%pom_add_plugin :maven-jar-plugin hibernate-accessor '
    <configuration>
        <archive><manifestEntries><Multi-Release>true</Multi-Release></manifestEntries></archive>
    </configuration>'

%files -f .mfiles
%doc AUTHORS.txt README.md
%license LICENSE

%changelog
%autochangelog
