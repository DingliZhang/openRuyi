# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perfmark
Version:        0.27.0
Release:        %autorelease
Summary:        Low-overhead tracing for Java applications
License:        Apache-2.0
URL:            https://github.com/perfmark/perfmark
VCS:            git:https://github.com/perfmark/perfmark.git
#!RemoteAsset:  sha256:868b3090e95304be054aa646e3f131cc04229041db9ff6b2371d4613f158fe5b
Source0:        https://codeload.github.com/perfmark/perfmark/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:22c175c2c1823667630c84e73225767f5970492d8e6cbffb81a6575dba472d26
Source1:        https://maven.aliyun.com/repository/central/io/perfmark/perfmark-api/%{version}/perfmark-api-%{version}.pom
#!RemoteAsset:  sha256:ef905515dc9abd7c9aeb212b2ffd93a87c04eeed54f1a4459ab03de6c504b38c
Source2:        https://maven.aliyun.com/repository/central/io/perfmark/perfmark-impl/%{version}/perfmark-impl-%{version}.pom
#!RemoteAsset:  sha256:609de324127fe7055f8ebad799c86871ee1392343b79fcd50b8d84fba4729008
Source3:        https://maven.aliyun.com/repository/central/io/perfmark/perfmark-java6/%{version}/perfmark-java6-%{version}.pom
#!RemoteAsset:  sha256:b35e5da6de338f361793ab2e222fc929246dec0b02bfdcdf44413d5d4fc8cac1
Source4:        https://maven.aliyun.com/repository/central/io/perfmark/perfmark-java7/%{version}/perfmark-java7-%{version}.pom
#!RemoteAsset:  sha256:50d9c1f54c7eee30bd37dce12c53a11e2a4ba877f899b0ec4c4cfb6e605d9fed
Source5:        https://maven.aliyun.com/repository/central/io/perfmark/perfmark-java9/%{version}/perfmark-java9-%{version}.pom
#!RemoteAsset:  sha256:15edef85d1ef35e30cb149e304055d9672af252ecb10918a0442d79948bf921f
Source6:        https://maven.aliyun.com/repository/central/io/perfmark/perfmark-java15/%{version}/perfmark-java15-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dproject.build.sourceEncoding=UTF-8 -Djvm=%{_jvmdir}/java-21-openjdk/bin/java -DargLine=-Djava.security.manager=allow

# SecurityManagerTest exercises installation of a security manager.
BuildRequires:  java-21-openjdk-headless
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
PerfMark records timing marks for tracing work across threads and RPCs.
Its API operates without a recorder until a runtime provider is installed.

%package impl
Summary:        PerfMark tracing implementation and runtime providers

%description impl
The recorder, storage and generation providers selected at run time by
PerfMark according to the capabilities of the Java virtual machine.

%prep
# SecurityManagerTest permits reading JARs only under a perfmark directory.
%autosetup -c -n %{name}
mv %{name}-%{version}/{api,impl,java6,java7,java9,java15,testing,README.md,LICENSE,NOTICE} .
# The backwards compatibility matrix requires prebuilt historical API jars.
find . -name '*.jar' -delete
rm api/src/test/java/io/perfmark/CompatibilityTest.java

cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.perfmark</groupId>
  <artifactId>perfmark-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>api</module>
    <module>impl</module>
    <module>java6</module>
    <module>java7</module>
    <module>java9</module>
    <module>java15</module>
  </modules>
</project>
POM
%mvn_package :perfmark-reactor __noinstall
cp -p %{SOURCE1} api/pom.xml
cp -p %{SOURCE2} impl/pom.xml
cp -p %{SOURCE3} java6/pom.xml
cp -p %{SOURCE4} java7/pom.xml
cp -p %{SOURCE5} java9/pom.xml
cp -p %{SOURCE6} java15/pom.xml

# Gradle runs the API tests with the implementation and the base recorder
# on the class path. Run them in the base recorder module to avoid a cycle.
mv api/src/test/java/io/perfmark/*.java java6/src/test/java/io/perfmark/
for part in api impl java6 java7 java9 java15; do
    case $part in
        java9) release=9 ;;
        java15) release=15 ;;
        *) release=8 ;;
    esac
    %pom_xpath_inject pom:project "<properties>
      <maven.compiler.release>$release</maven.compiler.release>
      <maven.compiler.testRelease>17</maven.compiler.testRelease>
    </properties>" "$part"
    %pom_add_dep com.google.errorprone:error_prone_annotations:any:provided "$part"
    if [ "$part" != api ]; then
        %mvn_package :perfmark-$part impl
        %pom_add_dep junit:junit:any:test "$part"
        # Surefire otherwise infers JUnit 3 from a versionless dependency.
        %pom_add_plugin :maven-surefire-plugin "$part" '
          <dependencies>
            <dependency>
              <groupId>org.apache.maven.surefire</groupId>
              <artifactId>surefire-junit4</artifactId>
              <version>SYSTEM</version>
            </dependency>
          </dependencies>'
        %pom_add_dep com.google.truth:truth:any:test "$part"
    fi
done
%pom_change_dep :perfmark-api io.perfmark:perfmark-api:%{version}:compile impl
for part in java6 java7 java9 java15; do
    %pom_change_dep :perfmark-impl io.perfmark:perfmark-impl:%{version}:compile "$part"
    %pom_add_dep io.perfmark:perfmark-api:%{version}:test "$part"
    mkdir -p "$part"/src/test/java/io/perfmark/testing
    cp testing/src/main/java/io/perfmark/testing/MarkHolderTest.java "$part"/src/test/java/io/perfmark/testing/
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files impl -f .mfiles-impl
%license LICENSE NOTICE

%changelog
%autochangelog
