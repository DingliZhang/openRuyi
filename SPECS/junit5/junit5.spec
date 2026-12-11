# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit5
Version:        5.9.3
Release:        %autorelease
Summary:        JUnit Jupiter, Platform, and Vintage Java test framework
License:        EPL-2.0
URL:            https://github.com/junit-team/junit-framework
#!RemoteAsset:  sha256:5e6fa7f4913fd0c64728877cc8755d6a6fd1a155c0f9f896984f4327d7bc36bc
Source0:        %{url}/archive/refs/tags/r%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:e17a1fde4782f2fc23b42deca75c0b0566d5c29850d0306be65c5da73b802178
Source1:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-commons/1.9.3/junit-platform-commons-1.9.3.pom
#!RemoteAsset:  sha256:1c5ab7fcebe3a601183979baafbf2f40e5543882a7ca23e9f9eb719195a747d5
Source2:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-engine/1.9.3/junit-platform-engine-1.9.3.pom
#!RemoteAsset:  sha256:0b7ccb4425e8209a0335cf83d63cc3672bf8d9110c6966efe7977d1166648f27
Source3:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-launcher/1.9.3/junit-platform-launcher-1.9.3.pom
#!RemoteAsset:  sha256:497d783e49bf9eac565e2a71ba4a0d4b83713f103d05411516766c0779f88529
Source4:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-api/1.9.3/junit-platform-suite-api-1.9.3.pom
#!RemoteAsset:  sha256:b91ff2050f0770de87452dc3cc18e89569c4d458b06457b53dc05b696371c591
Source5:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-commons/1.9.3/junit-platform-suite-commons-1.9.3.pom
#!RemoteAsset:  sha256:c13056002220fdb9b19f7815af1084a26f7652e9e8404a1c8b5bdaa9406d7d92
Source6:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-engine/1.9.3/junit-platform-suite-engine-1.9.3.pom
#!RemoteAsset:  sha256:4d418cf0c4ac0c86ad91390f2fdafc714ee53e44c0a07c318c860031e05a214f
Source7:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite/1.9.3/junit-platform-suite-1.9.3.pom
#!RemoteAsset:  sha256:3a628bf6d28bd6938683a830564ebe977e29d384c8db2bbb55c6292eb5ae820d
Source8:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-runner/1.9.3/junit-platform-runner-1.9.3.pom
#!RemoteAsset:  sha256:7f72956562bed4911d3217f90de0b0d240dd9256f857df5a24bbeb0154b4141b
Source9:        https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-api/5.9.3/junit-jupiter-api-5.9.3.pom
#!RemoteAsset:  sha256:0f5fd76769fde6d247308f836dff134c8b52f65a42e54b8d0ada0416f30a737a
Source10:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-engine/5.9.3/junit-jupiter-engine-5.9.3.pom
#!RemoteAsset:  sha256:1c0cc243beba78864286254b4552aabcd517acc322000263691c41525fc7b5f6
Source11:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-params/5.9.3/junit-jupiter-params-5.9.3.pom
#!RemoteAsset:  sha256:76aa638b01117a0d2b5583d185cfc64a41ddc4f44d83ea30806fb7ab1554e335
Source12:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-migrationsupport/5.9.3/junit-jupiter-migrationsupport-5.9.3.pom
#!RemoteAsset:  sha256:1484960ab2c10f7997265116989bb3b18db55c929fac59fdea74b8b2c7795a46
Source13:       https://maven.aliyun.com/repository/central/org/junit/vintage/junit-vintage-engine/5.9.3/junit-vintage-engine-5.9.3.pom
#!RemoteAsset:  sha256:6dd7d9407b3183b16b690308f11a4489b3f399f227057b700447a47031103a9a
Source14:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter/5.9.3/junit-jupiter-5.9.3.pom
Source15:       reactor-pom.xml
Source16:       modules.list
Source17:       JupiterCheck.java
BuildArch:      noarch
BuildSystem:    maven

# Start with the Java modules required by build-tool test runners. Restoring
# the Gradle suite and Kotlin extensions requires their separate toolchain.
BuildOption(build):  -j -f
BuildOption(build):  -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8
BuildRequires:  maven-local
BuildRequires:  mvn(com.univocity:univocity-parsers)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  mvn(org.opentest4j:opentest4j) >= 1.3.0

%description
JUnit Jupiter provides Java test APIs and execution, JUnit Platform discovers
and launches tests, and JUnit Vintage executes existing JUnit 4 suites.

%prep
%autosetup -n junit-framework-r%{version}
install -pm 0644 %{SOURCE15} pom.xml

# Reuse Gradle's published artifact POMs, preserving the module dependencies.
while read -r artifact release module_name; do
    case "$artifact" in '#'*) continue ;; esac
    install -pm 0644 "%{_sourcedir}/$artifact-$release.pom" "$artifact/pom.xml"
    install -Dpm 0644 LICENSE.md "$artifact/src/main/resources/META-INF/LICENSE.md"
    install -pm 0644 LICENSE-notice.md "$artifact/src/main/resources/META-INF/LICENSE-notice.md"
    %pom_xpath_inject 'pom:project' "
<build>
  <plugins>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId>
      <artifactId>maven-jar-plugin</artifactId>
      <version>any</version>
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>$module_name</Automatic-Module-Name>
            <Implementation-Version>$release</Implementation-Version>
            <Specification-Version>$release</Specification-Version>
          </manifestEntries>
        </archive>
      </configuration>
    </plugin>
  </plugins>
</build>" "$artifact"
done < %{SOURCE16}

# Link the packaged CSV parser instead of embedding a second copy.
%pom_add_dep com.univocity:univocity-parsers:2.9.1 junit-jupiter-params
%pom_change_dep org.opentest4j:opentest4j org.opentest4j:opentest4j:1.3.0 junit-jupiter-api
%pom_change_dep org.opentest4j:opentest4j org.opentest4j:opentest4j:1.3.0 junit-platform-engine

# Gradle's publication POMs mark implementation dependencies as runtime.
# Maven needs these APIs on the compile classpath for the suite sources.
%pom_change_dep org.junit.platform:junit-platform-engine org.junit.platform:junit-platform-engine:1.9.3:compile junit-platform-suite-commons
%pom_change_dep org.junit.platform:junit-platform-suite-api org.junit.platform:junit-platform-suite-api:1.9.3:compile junit-platform-suite-commons
%pom_change_dep org.junit.platform:junit-platform-suite-commons org.junit.platform:junit-platform-suite-commons:1.9.3:compile junit-platform-suite-engine
%pom_change_dep org.junit.platform:junit-platform-suite-commons org.junit.platform:junit-platform-suite-commons:1.9.3:compile junit-platform-runner

# Preserve the Java 9 module discovery implementation in the multi-release JAR.
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:any junit-platform-commons '
<executions>
  <execution>
    <id>compile-java9</id>
    <phase>process-classes</phase>
    <goals><goal>compile</goal></goals>
    <configuration>
      <release>9</release>
      <multiReleaseOutput>true</multiReleaseOutput>
      <compileSourceRoots>
        <compileSourceRoot>${project.basedir}/src/main/java9</compileSourceRoot>
      </compileSourceRoots>
    </configuration>
  </execution>
</executions>'

%mvn_package :junit5-reactor __noinstall

%check
classpath="$(xmvn-resolve org.apiguardian:apiguardian-api):$(xmvn-resolve org.opentest4j:opentest4j)"
classpath="$classpath:$(xmvn-resolve junit:junit):$(xmvn-resolve org.hamcrest:hamcrest)"
classpath="$classpath:$(xmvn-resolve com.univocity:univocity-parsers)"
while read -r artifact release module_name; do
    case "$artifact" in '#'*) continue ;; esac
    classpath="$classpath:$artifact/target/$artifact-$release.jar"
done < %{SOURCE16}
java -cp "$classpath" %{SOURCE17}

%files -f .mfiles
%doc README.md
%license LICENSE.md LICENSE-notice.md

%changelog
%autochangelog
