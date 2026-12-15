# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ehcache
Version:        3.11.1
Release:        %autorelease
Summary:        Java caching library with JCache support
License:        Apache-2.0
URL:            https://github.com/ehcache/ehcache3
VCS:            git:https://github.com/ehcache/ehcache3.git
#!RemoteAsset:  sha256:c535af58cfa7341880637dba2f5ff38eb6ace605572f7e4ab6ed342cd75dd40c
Source0:        https://codeload.github.com/ehcache/ehcache3/tar.gz/refs/tags/v%{version}#/ehcache3-v%{version}.tar.gz
#!RemoteAsset:  sha256:d8f9dc5ec3c47c23b57f1efed0e924e5144b5c02e78ce09ab04039e50cbb1a64
Source1:        https://maven.aliyun.com/repository/central/org/ehcache/ehcache/%{version}/ehcache-%{version}.pom
#!RemoteAsset:  sha256:528edc243037a2f310cda1d5051512e97f061467a987a72346f4d197a8d570f4
Source2:        https://codeload.github.com/Terracotta-OSS/statistics/tar.gz/refs/tags/v2.1.3#/statistics-v2.1.3.tar.gz
#!RemoteAsset:  sha256:e6b00dcc53c2c83b7e3b7cf20f31fe3f6a05b004148ac88a5fa61efa7dcc7402
Source3:        https://codeload.github.com/Terracotta-OSS/offheap-store/tar.gz/refs/tags/v2.5.6#/offheap-store-v2.5.6.tar.gz
#!RemoteAsset:  sha256:3310324b307c60be52aaa86074b15f403603adbad8725d5607b609b86fbfc84d
Source4:        https://codeload.github.com/Terracotta-OSS/terracotta-utilities/tar.gz/refs/tags/v0.0.19#/terracotta-utilities-v0.0.19.tar.gz
#!RemoteAsset:  sha256:95b49226f4a139af2f288721d4aba0f89d2b690f06ef1089ec7a50dce82f43cb
Source5:        https://codeload.github.com/ehcache/sizeof/tar.gz/refs/tags/v0.4.4#/sizeof-v0.4.4.tar.gz
#!RemoteAsset:  sha256:8cd99daa43cfb4a8171e8a9a2740b53df207ab2e1646da873acee6674f31d8a4
Source6:        https://codeload.github.com/Terracotta-OSS/fast-restartable-store/tar.gz/refs/tags/v1.6.11#/fast-restartable-store-v1.6.11.tar.gz
#!RemoteAsset:  sha256:5561e139ec8d2b16d8913aa77351797dff41929d5eb7cd63a29df4c9a44adcd1
Source7:        https://codeload.github.com/highsource/jaxb-tools/tar.gz/refs/tags/4.0.16#/jaxb-tools-4.0.16.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime:4)
BuildRequires:  mvn(com.sun.istack:istack-commons-tools)
BuildRequires:  mvn(com.sun.xml.bind.external:relaxng-datatype)
BuildRequires:  mvn(com.sun.xml.bind.external:rngom)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(javax.cache:cache-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.component.annotations)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Ehcache is a Java cache with heap, off-heap and disk stores. The library
includes the JCache provider and supports programmatic and XML configuration.

%prep
%setup -q -n ehcache3-%{version} -a 2 -a 3 -a 4 -a 5 -a 6
cp -p %{SOURCE1} pom.xml
rm -rf gradle/wrapper
# Extract only the XJC plugin sources and the upstream service descriptor.
mkdir plugins
tar -xf %{SOURCE7} -C plugins --strip-components=5 --wildcards \
    'jaxb-tools-*/jaxb-plugins-parent/jaxb-plugins/src/main/java/org/jvnet/jaxb/plugin/fluent_api/*.java' \
    'jaxb-tools-*/jaxb-plugins-parent/jaxb-plugins/src/main/resources/META-INF/services/com.sun.tools.xjc.Plugin'

# Assemble the default artifact described in ehcache/build.gradle.
mkdir -p src/main/java src/main/resources/META-INF/services
cp -a ehcache-{api,core,impl}/src/main/java/org ehcache-impl/src/unsafe/java/org src/main/java/
factory=META-INF/services/org.ehcache.core.spi.service.ServiceFactory
cat ehcache-{core,impl}/src/main/resources/$factory > src/main/resources/$factory

cp -a ehcache-xml/ehcache-xml-spi/src/main/java/org ehcache-xml/src/{common,main}/java/org \
    ehcache-107/src/main/java/org src/main/java/
cp -a ehcache-107/src/main/resources/. src/main/resources/
cp -p LICENSE NOTICE ehcache-xml/src/common/schema/*.xsd src/main/resources/

# XJC 4 parses Jakarta bindings. Adapt just the compiler input, keeping
# the published schemas unchanged. Annox only suppresses javac warnings.
cp -a ehcache-xml/src/common/schema .
sed -i -e 's@http://java.sun.com/xml/ns/jaxb@https://jakarta.ee/xml/ns/jaxb@g' \
    -e 's/jaxb:version="2.0"/jaxb:version="3.0"/g' \
    -e '/xmlns:annox=/d' -e '/<annox:annotate>/d' schema/*.xsd

# The VM moved the counter padding annotation in Java 9.
sed -i 's/@sun.misc.Contended/@jdk.internal.vm.annotation.Contended/' \
    src/main/java/org/ehcache/impl/internal/concurrent/ConcurrentHashMap.java

# Build the private libraries specified by gradle.properties and offheap-store.
mkdir licenses
for library in statistics-* offheap-store-* terracotta-utilities-* sizeof-* fast-restartable-store-*; do
    cp -p "$library/LICENSE" "licenses/$library"
done
cp -a {statistics-*,offheap-store-*,terracotta-utilities-*/tools,sizeof-*}/src/main/java/org src/main/java/
cp -a {offheap-store-*,fast-restartable-store-*}/src/main/java/com src/main/java/
cp -p sizeof-*/src/hidden/resources/META-INF/MANIFEST.MF sizeof-agent.mf

# Use the Terracotta package names assigned by the upstream PackagePlugin.
mkdir -p src/main/java/org/ehcache/shadow/org
mv src/main/java/org/terracotta src/main/java/org/ehcache/shadow/org/
find src/main/java -name '*.java' -exec sed -i 's/org\.terracotta\./org.ehcache.shadow.org.terracotta./g' {} +

%pom_change_dep org.slf4j:slf4j-api ::any:compile
%pom_add_dep com.google.code.findbugs:jsr305::provided
%pom_add_dep com.google.code.findbugs:findbugs-annotations::provided
%pom_add_dep org.osgi:org.osgi.core::provided
%pom_add_dep org.osgi:org.osgi.service.component.annotations::provided
%pom_change_dep org.glassfish.jaxb:jaxb-runtime ::any:runtime
%pom_add_dep javax.xml.bind:jaxb-api
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Bundle-Name>Ehcache 3</Bundle-Name>
      <Bundle-SymbolicName>org.ehcache</Bundle-SymbolicName>
      <Bundle-Activator>org.ehcache.core.osgi.EhcacheActivator</Bundle-Activator>
      <Export-Package>!org.ehcache.jsr107.tck,!org.ehcache.*.internal.*,org.ehcache.*</Export-Package>
      <Import-Package>
        javax.cache.*;resolution:=optional,
        jdk.internal.misc;resolution:=optional,
        jdk.internal.vm.annotation;resolution:=optional,
        !javax.annotation,!sun.misc,javax.xml.bind*;version="[2.2,3)",*
      </Import-Package>
    </instructions>
  </configuration>'

# The sizeof instrumentation agent must only be visible in its own archive.
%pom_add_plugin :maven-antrun-plugin . '
  <executions>
    <execution>
      <phase>process-classes</phase>
      <goals><goal>run</goal></goals>
      <configuration>
        <target>
          <property name="agent" value="org/ehcache/sizeof/impl"/>
          <jar destfile="${project.build.outputDirectory}/${agent}/sizeof-agent.jar"
               manifest="sizeof-agent.mf"
               basedir="${project.build.outputDirectory}" includes="${agent}/SizeOfAgent.class"/>
          <delete file="${project.build.outputDirectory}/${agent}/SizeOfAgent.class"/>
        </target>
      </configuration>
    </execution>
  </executions>'

%build -p
# Use the upstream fluent API plugin with the Jakarta XJC toolchain.
# Target 2.3 emits javax.xml.bind imports for the default Ehcache artifact.
xjc_cp=$(xmvn-resolve -c \
    com.sun.istack:istack-commons-runtime:4 com.sun.istack:istack-commons-tools \
    com.sun.xml.bind.external:relaxng-datatype com.sun.xml.bind.external:rngom \
    com.sun.xml.dtd-parser:dtd-parser jakarta.activation:jakarta.activation-api:2 \
    jakarta.xml.bind:jakarta.xml.bind-api:4 org.glassfish.jaxb:codemodel \
    org.glassfish.jaxb:jaxb-core org.glassfish.jaxb:jaxb-runtime:4 org.glassfish.jaxb:jaxb-xjc \
    org.glassfish.jaxb:txw2:4 org.glassfish.jaxb:xsom)
mkdir -p fluent/META-INF/services
javac -cp "$xjc_cp" -d fluent plugins/java/org/jvnet/jaxb/plugin/fluent_api/*.java
grep -Fx 'org.jvnet.jaxb.plugin.fluent_api.FluentApiPlugin' \
    plugins/resources/META-INF/services/com.sun.tools.xjc.Plugin \
    > fluent/META-INF/services/com.sun.tools.xjc.Plugin
java -cp "fluent:$xjc_cp" com.sun.tools.xjc.Driver -extension -nv -no-header \
    -target 2.3 -Xfluent-api -d src/main/java schema/ehcache-{core,multi}.xsd

%files -f .mfiles
%doc README.adoc
%license LICENSE NOTICE licenses

%changelog
%autochangelog
