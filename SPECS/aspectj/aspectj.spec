# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aspectj
Version:        1.9.27
Release:        %autorelease
Summary:        AspectJ runtime and load-time weaver
License:        EPL-2.0 AND Apache-1.1 AND BSD-3-Clause
URL:            https://github.com/eclipse-aspectj/aspectj
VCS:            git:https://github.com/eclipse-aspectj/aspectj.git
#!RemoteAsset:  sha256:7a13915e2177ebee8bc9b52ff9d4416cbb97f8020c0ae7e5320d5bc2c921b0c1
Source0:        https://codeload.github.com/eclipse-aspectj/aspectj/tar.gz/refs/tags/V1_9_27#/aspectj-V1_9_27.tar.gz
#!RemoteAsset:  sha256:e2e3c2c4e9ca88ed44438a8d895878c52629ddbccffa77561752d015e6899ad5
Source1:        https://maven.aliyun.com/repository/central/org/aspectj/aspectjrt/%{version}/aspectjrt-%{version}.pom
#!RemoteAsset:  sha256:92c96baaa40c7566b991e88f4bb585d3387779903f5a385c990545b138a2457d
Source2:        https://maven.aliyun.com/repository/central/org/aspectj/aspectjweaver/%{version}/aspectjweaver-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
AspectJ provides runtime support for aspect-oriented programming in Java.
The weaver includes the pointcut matcher and the load-time weaving agent.

%prep
%autosetup -n aspectj-1_9_27
# Use the upstream runtime and weaver assemblies without the Eclipse compiler.
mkdir -p aspectjrt/src/main/java aspectjweaver/src/main/{java,resources}
cp -p %{SOURCE1} aspectjrt/pom.xml
cp -p %{SOURCE2} aspectjweaver/pom.xml
cp -a runtime/src/main/java/. aspectjrt/src/main/java/
for module in runtime util bridge asm org.aspectj.matcher bcel-builder weaver loadtime; do
    cp -a "$module"/src/main/java/. aspectjweaver/src/main/java/
done
cp -a {bridge,org.aspectj.matcher,weaver}/src/main/resources/. aspectjweaver/src/main/resources/
version_file=aspectjweaver/src/main/resources/org/aspectj/bridge/version.properties
build_time=$(LC_ALL=C date -u -r "$version_file" '+%%A %%b %%-d, %%Y at %%H:%%M:%%S %%Z')
echo "version.text=%{version}" > "$version_file"
echo "version.time_text=$build_time" >> "$version_file"
sed -n '/^\/\* ===/,/^ \*\//p' bcel-builder/src/main/java/org/aspectj/apache/bcel/Constants.java > LICENSE-BCEL
test -s LICENSE-BCEL
cp -p %{_licensedir}/objectweb-asm/LICENSE.txt LICENSE-ASM
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.aspectj</groupId>
  <artifactId>aspectj-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>aspectjrt</module>
    <module>aspectjweaver</module>
  </modules>
</project>
EOF
%mvn_package :aspectj-reactor __noinstall
%pom_add_dep commons-logging:commons-logging:any:provided aspectjweaver
%pom_add_dep org.ow2.asm:asm aspectjweaver
%pom_add_dep org.ow2.asm:asm-commons aspectjweaver
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin aspectjrt '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>org.aspectj.runtime</Automatic-Module-Name>
                <Implementation-Version>%{version}</Implementation-Version>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin aspectjweaver '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>org.aspectj.weaver</Automatic-Module-Name>
                <Implementation-Version>%{version}</Implementation-Version>
                <Premain-Class>org.aspectj.weaver.loadtime.Agent</Premain-Class>
                <Agent-Class>org.aspectj.weaver.loadtime.Agent</Agent-Class>
                <Can-Redefine-Classes>true</Can-Redefine-Classes>
            </manifestEntries>
        </archive>
    </configuration>'
# Isolate the agent's ASM from application classes as in aspectjweaver/pom.xml.
%pom_add_plugin org.apache.maven.plugins:maven-shade-plugin aspectjweaver '
    <configuration>
        <artifactSet>
            <includes><include>org.ow2.asm:*</include></includes>
        </artifactSet>
        <relocations>
            <relocation>
                <pattern>org.objectweb.asm</pattern>
                <shadedPattern>aj.org.objectweb.asm</shadedPattern>
            </relocation>
        </relocations>
    </configuration>
    <executions>
        <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
        </execution>
    </executions>'

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-BCEL LICENSE-ASM

%changelog
%autochangelog
