# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           conscrypt
Version:        2.10.0
Release:        %autorelease
Summary:        Java security provider based on BoringSSL
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://conscrypt.org/
VCS:            git:https://github.com/google/conscrypt.git
#!RemoteAsset:  sha256:b68b093e6f55e331b5d7c462ec16517310608035cf8dca22d16511b4af67a619
Source0:        https://codeload.github.com/google/conscrypt/tar.gz/refs/tags/%{version}#/conscrypt-%{version}.tar.gz
#!RemoteAsset:  sha256:8cfdbe5ed4d8bbbe3765eb52c9ab506f956fc2571bca49dcab4892919e3d101a
Source1:        https://maven.aliyun.com/repository/central/org/conscrypt/conscrypt-openjdk/%{version}/conscrypt-openjdk-%{version}.pom
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  boringssl
BuildRequires:  gawk
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
Conscrypt implements Java security and TLS APIs using BoringSSL. The
OpenJDK provider and its native JNI library are installed together.

%prep
%autosetup
cp -p %{_licensedir}/boringssl/LICENSE LICENSE.boringssl
cp -p %{SOURCE1} pom.xml
# The published POM aggregates native classifiers. Build the Linux
# provider against the distribution library for the current architecture.
%pom_xpath_set pom:project/pom:packaging jar
mkdir -p src/{main,test}/{java,resources}
cp -a {common,openjdk}/src/main/java/. src/main/java/
cp -a {common,openjdk}/src/test/java/. testing/src/main/java/. src/test/java/
cp -a {common,openjdk}/src/test/resources/. src/test/resources/

%pom_add_dep junit:junit:any:test
%pom_add_dep org.mockito:mockito-core:any:test
%pom_add_dep com.google.truth:truth:any:test
%pom_add_dep org.bouncycastle:bcprov-jdk18on:any:test
%pom_add_dep org.bouncycastle:bcpkix-jdk18on:any:test

ssl_version=$(rpm -q --qf '%%{VERSION}' boringssl)
mkdir -p src/main/resources/org/conscrypt
IFS=. read -r major minor patch <<< "%{version}"
cat > src/main/resources/org/conscrypt/conscrypt.properties <<PROPERTIES
org.conscrypt.version.major=$major
org.conscrypt.version.minor=$minor
org.conscrypt.version.patch=$patch
org.conscrypt.boringssl.version=$ssl_version
PROPERTIES

%pom_add_plugin org.apache.felix:maven-bundle-plugin . "
    <configuration>
      <instructions>
        <Bundle-SymbolicName>org.conscrypt</Bundle-SymbolicName>
        <Automatic-Module-Name>org.conscrypt</Automatic-Module-Name>
        <BoringSSL-Version>$ssl_version</BoringSSL-Version>
        <Import-Package>!android.util,*</Import-Package>
        <Export-Package>org.conscrypt.*</Export-Package>
      </instructions>
    </configuration>
    <executions><execution><phase>process-classes</phase>
      <goals><goal>manifest</goal></goals>
    </execution></executions>"
%pom_add_plugin :maven-jar-plugin . '
    <configuration><archive>
      <manifestFile>target/classes/META-INF/MANIFEST.MF</manifestFile>
    </archive></configuration>'

# The OpenJDK suite runs with both socket implementations. Interop tests
# run in a separate JVM without the provider installed as the default.
%pom_add_plugin :maven-surefire-plugin . '
    <dependencies>
      <dependency>
        <groupId>org.apache.maven.surefire</groupId>
        <artifactId>surefire-junit4</artifactId>
        <version>SYSTEM</version>
      </dependency>
    </dependencies>
    <configuration>
      <argLine>--add-opens=java.base/java.net=ALL-UNNAMED -Xmx1500m -XX:ActiveProcessorCount=4 -Djava.library.path=${project.basedir}</argLine>
      <includes><include>**/ConscryptOpenJdkSuite.java</include></includes>
    </configuration>
    <executions>
      <execution>
        <id>fd-socket</id>
        <goals><goal>test</goal></goals>
        <configuration>
          <reportNameSuffix>fd</reportNameSuffix>
          <systemPropertyVariables>
            <org.conscrypt.useEngineSocketByDefault>false</org.conscrypt.useEngineSocketByDefault>
          </systemPropertyVariables>
        </configuration>
      </execution>
      <execution>
        <id>interop</id>
        <goals><goal>test</goal></goals>
        <configuration>
          <reportNameSuffix>interop</reportNameSuffix>
          <includes combine.self="override">
            <include>**/ConscryptEngineTest.java</include>
            <include>**/RenegotiationTest.java</include>
          </includes>
        </configuration>
      </execution>
    </executions>'

%build -p
awk -f constants/src/gen/java/generate_blocklist.awk \
    constants/src/gen/java/cert_verify_proc_blocklist.inc \
    > src/main/java/org/conscrypt/StaticBlocklist.java
%{__cxx} %{build_cxxflags} -std=c++17 -I%{_includedir}/boringssl \
    constants/src/gen/cpp/generate_constants.cc -o generate_constants
./generate_constants > src/main/java/org/conscrypt/NativeConstants.java

%{__cxx} %{build_cxxflags} -std=c++17 -fPIC -DCONSCRYPT_OPENJDK \
    -Icommon/src/jni/main/include -Icommon/src/jni/unbundled/include \
    -I%{java_home}/include -I%{java_home}/include/linux \
    -I%{_includedir}/boringssl common/src/jni/main/cpp/conscrypt/*.cc \
    -shared %{build_ldflags} -Wl,-z,defs,--exclude-libs,ALL \
    -L%{_libdir}/boringssl -lssl -lcrypto -lpthread -ldl \
    -o libconscrypt_openjdk_jni.so

%install -a
install -Dpm 0755 libconscrypt_openjdk_jni.so %{buildroot}%{_libdir}/libconscrypt_openjdk_jni.so

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/*.txt LICENSE.boringssl
%{_libdir}/libconscrypt_openjdk_jni.so

%changelog
%autochangelog
