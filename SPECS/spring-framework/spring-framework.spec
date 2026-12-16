# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           spring-framework
Version:        5.3.39
Release:        %autorelease
Summary:        Spring Framework core, application context and JDBC support
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/spring-projects/spring-framework
VCS:            git:https://github.com/spring-projects/spring-framework.git
#!RemoteAsset:  sha256:cf5586c2f5a127caf8858e119cc7595b4f48b914ab2f1902ba522b257f8bf0d1
Source0:        https://codeload.github.com/spring-projects/spring-framework/tar.gz/refs/tags/v%{version}#/spring-framework-v%{version}.tar.gz
#!RemoteAsset:  sha256:f6d481093e75767cba1ac7e1db38f8f692cbe3e38744693371a75aeb21c6148b
Source1:        https://maven.aliyun.com/repository/central/org/springframework/spring-framework-bom/%{version}/spring-framework-bom-%{version}.pom
#!RemoteAsset:  sha256:941839dd589efafbd2cc690478b3a922c076deff121fb2e4ad438be61d2bc4a8
Source2:        https://maven.aliyun.com/repository/central/org/springframework/spring-jcl/%{version}/spring-jcl-%{version}.pom
#!RemoteAsset:  sha256:c8a6afa062fd7a5e83450f6097fcd16708aa18fac335c4ca95542992dd710169
Source3:        https://maven.aliyun.com/repository/central/org/springframework/spring-core/%{version}/spring-core-%{version}.pom
#!RemoteAsset:  sha256:a30431d17da9435b1cc2e71f2ae6d12c2d9d0dd5f5b3781c5c21da037dad6906
Source4:        https://maven.aliyun.com/repository/central/org/springframework/spring-beans/%{version}/spring-beans-%{version}.pom
#!RemoteAsset:  sha256:d7b05e4e08fff9aef922e2f61873e4e6961fcefb30ee0fbcb1abfb1d1b7b54bd
Source5:        https://maven.aliyun.com/repository/central/org/springframework/spring-expression/%{version}/spring-expression-%{version}.pom
#!RemoteAsset:  sha256:bca37bf12d6c0f131430345b4400eed81936c009a63fbf3586fd9efb04d16a21
Source6:        https://maven.aliyun.com/repository/central/org/springframework/spring-instrument/%{version}/spring-instrument-%{version}.pom
#!RemoteAsset:  sha256:3152a0a0e2a9f871b4056845c46037b723031fb03f88eac03d5acdcc93c5904f
Source7:        https://maven.aliyun.com/repository/central/org/springframework/spring-aop/%{version}/spring-aop-%{version}.pom
#!RemoteAsset:  sha256:47250106733c977ff96491464946efff9c8eb11fa04893fef72bf15eb6f0ec73
Source8:        https://maven.aliyun.com/repository/central/org/springframework/spring-context/%{version}/spring-context-%{version}.pom
#!RemoteAsset:  sha256:a4bce9fc1ea624c0428fc75f64851607c5ed3ac6b06520556022b4436f1f08ea
Source9:        https://maven.aliyun.com/repository/central/org/springframework/spring-tx/%{version}/spring-tx-%{version}.pom
#!RemoteAsset:  sha256:d22fcbd10c68734fe7e5298e570f706f4bb7b6e54213ac02ebd74d7401317a7a
Source10:        https://maven.aliyun.com/repository/central/org/springframework/spring-jdbc/%{version}/spring-jdbc-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Build the Java adapters of Spring Framework.
Patch0:         2000-build-java-adapters.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dmaven.compiler.parameters=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires:  mvn(jakarta.enterprise.concurrent:jakarta.enterprise.concurrent-api)
BuildRequires:  mvn(jakarta.resource:jakarta.resource-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires:  mvn(jakarta.xml.ws:jakarta.xml.ws-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.money:money-api)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.derby:derby)
BuildRequires:  mvn(org.apache.derby:derbytools)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.aspectj:aspectjweaver)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Spring provides dependency injection, resource and data access abstractions,
declarative transactions, expression evaluation and JDBC integration.
This build targets Java and Groovy applications with Reactor support.

%prep
%autosetup -p1
# Expand the distribution notice with the upstream release year.
sed -i 's/${version}/%{version}/g;s/${copyright}/2024/g' src/docs/dist/notice.txt
mkdir -p spring-framework-bom
cp -p %{SOURCE1} spring-framework-bom/pom.xml
cp -p %{SOURCE2} spring-jcl/pom.xml
cp -p %{SOURCE3} spring-core/pom.xml
cp -p %{SOURCE4} spring-beans/pom.xml
cp -p %{SOURCE5} spring-expression/pom.xml
cp -p %{SOURCE6} spring-instrument/pom.xml
cp -p %{SOURCE7} spring-aop/pom.xml
cp -p %{SOURCE8} spring-context/pom.xml
cp -p %{SOURCE9} spring-tx/pom.xml
cp -p %{SOURCE10} spring-jdbc/pom.xml
for dep in org.apache.logging.log4j:log4j-api org.slf4j:slf4j-api; do
    %pom_add_dep "$dep:any:provided" spring-jcl
done
for dep in io.netty:netty-buffer io.projectreactor:reactor-core \
        io.projectreactor.tools:blockhound org.reactivestreams:reactive-streams \
        com.google.code.findbugs:jsr305 net.sf.jopt-simple:jopt-simple \
        io.netty:netty-common org.apache.ant:ant \
        org.aspectj:aspectjweaver; do
    %pom_add_dep "$dep:any:provided" spring-core
done
for dep in javax.inject:javax.inject org.codehaus.groovy:groovy-all \
        org.yaml:snakeyaml; do
    %pom_add_dep "$dep:any:provided" spring-beans
done
for dep in javax.annotation:javax.annotation-api org.apache.commons:commons-pool2 \
        com.google.code.findbugs:jsr305 org.aspectj:aspectjweaver; do
    %pom_add_dep "$dep:any:provided" spring-aop
done
for dep in org.codehaus.groovy:groovy-all javax.inject:javax.inject \
        javax.annotation:javax.annotation-api javax.validation:validation-api \
        org.reactivestreams:reactive-streams joda-time:joda-time \
        org.aspectj:aspectjweaver jakarta.enterprise.concurrent:jakarta.enterprise.concurrent-api \
        jakarta.ejb:jakarta.ejb-api javax.money:money-api \
        jakarta.xml.ws:jakarta.xml.ws-api; do
    %pom_add_dep "$dep:any:provided" spring-context
done
for dep in jakarta.transaction:jakarta.transaction-api io.projectreactor:reactor-core \
        org.reactivestreams:reactive-streams jakarta.ejb:jakarta.ejb-api \
        jakarta.resource:jakarta.resource-api; do
    %pom_add_dep "$dep:any:provided" spring-tx
done
for dep in org.apache.derby:derby org.apache.derby:derbytools; do
    %pom_add_dep "$dep:any:provided" spring-jdbc
done
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.springframework</groupId>
  <artifactId>spring-framework-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>spring-framework-bom</module>
    <module>spring-jcl</module>
    <module>spring-core</module>
    <module>spring-beans</module>
    <module>spring-expression</module>
    <module>spring-instrument</module>
    <module>spring-aop</module>
    <module>spring-context</module>
    <module>spring-tx</module>
    <module>spring-jdbc</module>
  </modules>
</project>
EOF
%mvn_package :spring-framework-reactor __noinstall
for module in spring-{jcl,core,beans,expression,instrument,aop,context,tx,jdbc}; do
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin "$module" "
        <configuration>
            <archive>
                <manifestEntries>
                    <Automatic-Module-Name>${module/-/.}</Automatic-Module-Name>
                    <Implementation-Title>$module</Implementation-Title>
                    <Implementation-Version>%{version}</Implementation-Version>
                </manifestEntries>
            </archive>
        </configuration>"
done

# Build the Java adapters for the available providers.
rm spring-core/src/main/java/org/springframework/core/{CoroutinesUtils,KotlinReflectionParameterNameDiscoverer}.java
rm spring-aop/src/main/java/org/springframework/aop/interceptor/JamonPerformanceMonitorInterceptor.java
rm -r spring-context/src/main/java/org/springframework/scripting/bsh
sed -i '/registerScriptBeanDefinitionParser("bsh",/d' spring-context/src/main/java/org/springframework/scripting/config/LangNamespaceHandler.java
rm spring-context/src/main/java/org/springframework/validation/beanvalidation/MessageSourceResourceBundleLocator.java
rm spring-tx/src/main/java/org/springframework/transaction/jta/WebSphereUowTransactionManager.java

%pom_add_dep org.springframework:spring-instrument:%{version}:provided spring-context
%pom_xpath_inject pom:manifestEntries '
    <Premain-Class>org.springframework.instrument.InstrumentationSavingAgent</Premain-Class>
    <Agent-Class>org.springframework.instrument.InstrumentationSavingAgent</Agent-Class>
    <Can-Redefine-Classes>true</Can-Redefine-Classes>
    <Can-Retransform-Classes>true</Can-Retransform-Classes>
    <Can-Set-Native-Method-Prefix>false</Can-Set-Native-Method-Prefix>' spring-instrument

%pom_add_dep org.springframework:spring-context:%{version}:provided spring-tx spring-jdbc
%pom_add_dep org.springframework:spring-aop:%{version}:provided spring-tx

# The Java bean reader and its Groovy delegate share package-private types.
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin spring-beans '
    <configuration>
        <excludes>
            <exclude>**/GroovyBeanDefinitionReader.java</exclude>
        </excludes>
    </configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-antrun-plugin spring-beans '
    <executions>
        <execution>
            <phase>process-classes</phase>
            <goals><goal>run</goal></goals>
            <configuration>
                <target>
                    <property name="classpath" refid="maven.compile.classpath"/>
                    <exec executable="groovyc" failonerror="true">
                        <env key="CLASSPATH" value="${classpath}"/>
                        <arg value="-classpath"/>
                        <arg value="${classpath}"/>
                        <arg value="-j"/>
                        <arg value="-Jsource=11"/>
                        <arg value="-Jtarget=11"/>
                        <arg value="-d"/>
                        <arg value="${project.build.outputDirectory}"/>
                        <arg value="src/main/java/org/springframework/beans/factory/groovy/GroovyBeanDefinitionReader.java"/>
                        <arg value="src/main/groovy/org/springframework/beans/factory/groovy/GroovyDynamicElementReader.groovy"/>
                    </exec>
                </target>
            </configuration>
        </execution>
    </executions>'

# Reproduce spring-core.gradle's repack tasks with system CGLIB and Objenesis.
mkdir repack
cat > repack/pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.springframework</groupId>
  <artifactId>spring-repack</artifactId>
  <version>%{version}</version>
</project>
EOF
%pom_add_dep cglib:cglib repack
%pom_add_dep org.objenesis:objenesis repack
%pom_add_plugin org.apache.maven.plugins:maven-shade-plugin repack '
    <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <artifactSet>
            <includes>
                <include>cglib:cglib</include>
                <include>org.objenesis:objenesis</include>
            </includes>
        </artifactSet>
        <relocations>
            <relocation>
                <pattern>net.sf.cglib</pattern>
                <shadedPattern>org.springframework.cglib</shadedPattern>
            </relocation>
            <relocation>
                <pattern>org.objectweb.asm</pattern>
                <shadedPattern>org.springframework.asm</shadedPattern>
            </relocation>
            <relocation>
                <pattern>org.objenesis</pattern>
                <shadedPattern>org.springframework.objenesis</shadedPattern>
            </relocation>
        </relocations>
    </configuration>
    <executions>
        <execution>
            <phase>package</phase>
            <goals><goal>shade</goal></goals>
        </execution>
    </executions>'

%build -p
xmvn --offline --batch-mode -f repack/pom.xml -Dmaven.test.skip=true package
# Spring supplies patched versions of these classes as Java sources.
(
    cd spring-core/src/main/resources
    jar xf ../../../../repack/target/spring-repack-%{version}.jar org/springframework
    cd org/springframework/cglib
    rm -r beans
    rm core/{AbstractClassGenerator,AsmApi,ReflectUtils}*.class
    rm core/KeyFactory.class core/KeyFactory\$*.class
    rm proxy/{Enhancer,MethodProxy}*.class
)

%files -f .mfiles
%doc README.md
%license src/docs/dist/license.txt src/docs/dist/notice.txt

%changelog
%autochangelog
