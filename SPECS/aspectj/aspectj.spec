# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global eclipse_tag R4_41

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
#!RemoteAsset:  sha256:9eb04171ed49331439821bf0103da00a8fa860d86d1c7d1a771eb3f1facc6719
Source3:        https://maven.aliyun.com/repository/central/org/aspectj/aspectjtools/%{version}/aspectjtools-%{version}.pom
# AspectJ maintains a fork of JDT with changes to the parser and type system.
#!RemoteAsset:  sha256:86430eb0732c7fc151826051da49668abd0decfd888a855af426e1f7d2dc8e82
Source4:        https://codeload.github.com/eclipse-aspectj/eclipse.jdt.core/tar.gz/refs/tags/V1_9_27_1#/eclipse.jdt.core-V1_9_27_1.tar.gz
# Match the platform bundle versions in the JDT dependency management section.
#!RemoteAsset:  sha256:995e801eca5f8ebb0471d731226c2e4eab421e7933bec7c01280abe2c4e78304
Source5:        https://codeload.github.com/eclipse-equinox/equinox/tar.gz/refs/tags/%{eclipse_tag}#/equinox-%{eclipse_tag}.tar.gz
#!RemoteAsset:  sha256:235ea1a33d2388962b90179f64a66a48013ffe576a68210da970557870785b09
Source6:        https://codeload.github.com/eclipse-platform/eclipse.platform/tar.gz/refs/tags/%{eclipse_tag}#/eclipse.platform-%{eclipse_tag}.tar.gz
#!RemoteAsset:  sha256:5c70484fcbc01d3d8950db8e2afeea4ebdc3c05ed65940c22ef36dcfb35863d7
Source7:        https://codeload.github.com/eclipse-platform/eclipse.platform.ui/tar.gz/refs/tags/%{eclipse_tag}#/eclipse.platform.ui-%{eclipse_tag}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:jna-platform)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
%if %{without bootstrap}
BuildRequires:  mvn(org.aspectj:aspectjtools)
%endif
BuildRequires:  mvn(org.eclipse.platform:org.eclipse.osgi)
BuildRequires:  mvn(org.osgi:org.osgi.service.component.annotations)
BuildRequires:  mvn(org.osgi:org.osgi.service.event)
BuildRequires:  mvn(org.osgi:org.osgi.service.prefs)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
AspectJ provides runtime support for aspect-oriented programming in Java.
The weaver includes the pointcut matcher and the load-time weaving agent.

%package tools
Summary:        AspectJ compiler and development tools
License:        EPL-2.0 AND Apache-1.1 AND Apache-2.0 AND BSD-3-Clause
Requires:       %{name} = %{version}-%{release}
Requires:       javapackages-tools

%description tools
The ajc compiler compiles Java and AspectJ sources and weaves aspects
into existing class files. The tools JAR also provides the Ant tasks
and documentation generator.

%prep
%autosetup -n aspectj-1_9_27
tar -xf %{SOURCE4} eclipse.jdt.core-1_9_27_1/{LICENSE,NOTICE,org.eclipse.jdt.core,org.eclipse.jdt.core.compiler.batch}
tar -xf %{SOURCE5} equinox-%{eclipse_tag}/{NOTICE,bundles/org.eclipse.equinox.{app,common,preferences,registry}}
tar -xf %{SOURCE6} eclipse.platform-%{eclipse_tag}/{NOTICE,resources/bundles/org.eclipse.core.{filesystem,resources},runtime/bundles/org.eclipse.core.{contenttype,expressions,jobs,runtime}}
tar -xf %{SOURCE7} eclipse.platform.ui-%{eclipse_tag}/{NOTICE,bundles/org.eclipse.{core.commands,text}}
%if %{with bootstrap}
# The compiler from the upstream archive only weaves JDT's own aspects.
echo 'ea15a8e746ac30a8a10fc886bd6346d4e751fea01a322fed42503ed7d1ab589c  lib/aspectj/lib/aspectjtools.jar' | sha256sum -c -
mv lib/aspectj/lib/aspectjtools.jar bootstrap.jar
%endif
rm -r lib

# Follow the module lists in the upstream assembly descriptors.
mkdir -p aspectjrt/src/main/java aspectjweaver/src/main/{java,resources}
cp -p %{SOURCE1} aspectjrt/pom.xml
cp -p %{SOURCE2} aspectjweaver/pom.xml
cp -p %{SOURCE3} aspectjtools/pom.xml
cp -a runtime/src/main/java/. aspectjrt/src/main/java/
mkdir -p aspectjtools/src/main/{java,resources}
for module in ajde ajde.core ajdoc org.aspectj.ajdt.core taskdefs; do
    cp -a "$module"/src/main/java/. aspectjtools/src/main/java/
done
cp -a {ajde,org.aspectj.ajdt.core,taskdefs}/src/main/resources/. aspectjtools/src/main/resources/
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
cp -p %{_licensedir}/osgi-service-prefs/LICENSE LICENSE-OSGi
cp -p %{_licensedir}/osgi-service-prefs/NOTICE NOTICE-OSGi
cp -p eclipse.jdt.core-1_9_27_1/NOTICE NOTICE-JDT
cp -p equinox-%{eclipse_tag}/NOTICE NOTICE-Equinox
cp -p eclipse.platform-%{eclipse_tag}/NOTICE NOTICE-Platform
cp -p eclipse.platform.ui-%{eclipse_tag}/NOTICE NOTICE-UI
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
    <module>jdt</module>
    <module>aspectjtools</module>
  </modules>
</project>
EOF
%mvn_package :aspectjtools tools

# The private compiler must retain JDT option keys while relocating classes
# and message bundles. Use the complete relocation rules from the fork.
mkdir jdt
cat > jdt/pom.xml <<EOF
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.aspectj</groupId>
  <artifactId>org.eclipse.jdt.core</artifactId>
  <version>%{version}</version>
  <build>
    <plugins>
      <plugin>
        <artifactId>maven-shade-plugin</artifactId>
        <version>any</version>
        <executions>
          <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
            <configuration>
              <filters>
                <filter>
                  <artifact>*:*</artifact>
                  <excludes>
                    <exclude>META-INF/**</exclude>
                    <exclude>OSGI-*/**</exclude>
                    <exclude>org/apache/**</exclude>
                    <exclude>*.profile</exclude>
                  </excludes>
                </filter>
              </filters>
$(sed -n '/<relocations>/,/<\/relocations>/p' eclipse.jdt.core-1_9_27_1/org.eclipse.jdt.core/pom.xml)
            </configuration>
          </execution>
        </executions>
      </plugin>
    </plugins>
  </build>
</project>
EOF
%pom_add_dep org.eclipse.platform:org.eclipse.osgi jdt
%pom_add_dep org.osgi:org.osgi.service.prefs jdt
%pom_add_dep org.osgi:osgi.annotation jdt

%pom_add_dep org.apache.ant:ant:any:provided aspectjtools
%pom_add_dep org.aspectj:aspectjweaver:%{version} aspectjtools
%pom_add_dep org.aspectj:org.eclipse.jdt.core:%{version} aspectjtools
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
            <manifestSections>
                <manifestSection>
                    <name>org/aspectj/lang/</name>
                    <manifestEntries>
                        <Implementation-Version>%{version}</Implementation-Version>
                    </manifestEntries>
                </manifestSection>
            </manifestSections>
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

%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin aspectjtools '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>org.aspectj.tools</Automatic-Module-Name>
                <Implementation-Version>%{version}</Implementation-Version>
            </manifestEntries>
        </archive>
    </configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-shade-plugin aspectjtools '
    <configuration>
        <artifactSet>
            <includes><include>org.aspectj:*</include></includes>
        </artifactSet>
    </configuration>
    <executions>
        <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
        </execution>
    </executions>'

%build -p
%if %{with bootstrap}
compiler=bootstrap.jar
%else
compiler=$(xmvn-resolve org.aspectj:aspectjtools)
%endif
# Use the runtime sources for the JDT compilation class path.
mkdir -p runtime/target/classes jdt/target/classes
find runtime/src/main/java -name '*.java' | LC_ALL=C sort > runtime.files
javac --release 17 -encoding UTF-8 -d runtime/target/classes @runtime.files
platform=$(xmvn-resolve -c net.java.dev.jna:{jna,jna-platform} \
    org.eclipse.platform:org.eclipse.osgi org.osgi:osgi.annotation \
    org.osgi:org.osgi.service.{component.annotations,event,prefs})
# Build the Eclipse support classes used by the standalone compiler.
set -- equinox-%{eclipse_tag}/bundles/org.eclipse.equinox.{app,common,preferences,registry}/src \
    equinox-%{eclipse_tag}/bundles/org.eclipse.equinox.app/osgi \
    eclipse.platform-%{eclipse_tag}/resources/bundles/org.eclipse.core.{filesystem,resources}/src \
    eclipse.platform-%{eclipse_tag}/runtime/bundles/org.eclipse.core.{contenttype,expressions,jobs,runtime}/src \
    eclipse.platform.ui-%{eclipse_tag}/bundles/org.eclipse.{core.commands,text}/src \
    eclipse.platform.ui-%{eclipse_tag}/bundles/org.eclipse.text/projection
find "$@" -name '*.java' | LC_ALL=C sort > platform.files
javac --release 17 -encoding UTF-8 -cp "$platform" -d jdt/target/classes @platform.files
copy_resources() {
    local out=$PWD/jdt/target/classes tree
    for tree; do
        (cd "$tree"; find . -type f \( -name '*.rsc' -o -name '*.properties' -o -name '*.props' \) \
            -exec cp -p --parents -t "$out" {} +)
    done
}
copy_resources "$@"

# The Ant adapter belongs to ECJ and is excluded by AspectJ's JDT build.
set -- eclipse.jdt.core-1_9_27_1/org.eclipse.jdt.core/{aspectj,codeassist,dom,eval,formatter,model,search} \
    eclipse.jdt.core-1_9_27_1/org.eclipse.jdt.core.compiler.batch/src
find "$@" \( -name '*.java' -o -name '*.aj' \) ! -name JDTCompilerAdapter.java | LC_ALL=C sort > jdt.files
java -cp "$compiler" org.aspectj.tools.ajc.Main -17 -encoding UTF-8 \
    -classpath "$platform:$PWD/runtime/target/classes:$PWD/jdt/target/classes" \
    -d "$PWD/jdt/target/classes" @jdt.files
copy_resources "$@"
set --

%build -a
# The released POMs describe the assembled JARs. JDT and ASM are private
# copies relocated by Shade and do not belong on a consumer's class path.
mv .xmvn-reactor .xmvn-reactor-build
%mvn_artifact -DrequiresJava=17 %{SOURCE1} aspectjrt/target/aspectjrt-%{version}.jar
%mvn_artifact -DrequiresJava=17 %{SOURCE2} aspectjweaver/target/aspectjweaver-%{version}.jar
%mvn_artifact -DrequiresJava=17 %{SOURCE3} aspectjtools/target/aspectjtools-%{version}.jar

%install -a
%jpackage_script org.aspectj.tools.ajc.Main "" "" %{name}/aspectjtools ajc true

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-BCEL LICENSE-ASM

%files tools -f .mfiles-tools
%license LICENSE LICENSE-BCEL LICENSE-ASM
%license LICENSE-OSGi NOTICE-OSGi NOTICE-JDT NOTICE-Equinox NOTICE-Platform NOTICE-UI
%{_bindir}/ajc

%changelog
%autochangelog
