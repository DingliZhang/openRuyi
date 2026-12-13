# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# Keep maven-local's build macros and launcher for the JUnit reactor.
%if %{defined buildsystem_maven_generate_buildrequires}
%undefine buildsystem_maven_conf
%undefine buildsystem_maven_generate_buildrequires
%undefine buildsystem_maven_build
%undefine buildsystem_maven_install
%endif
%global jpb_env XDG_DATA_DIRS="$PWD/target/data"

%global platform_version 1.14.2
%global jte_version 3.2.1

Name:           junit5
Version:        5.14.2
Release:        %autorelease
Summary:        JUnit Jupiter, Platform, and Vintage Java test framework
License:        EPL-2.0
URL:            https://github.com/junit-team/junit-framework
VCS:            git:https://github.com/junit-team/junit-framework.git
#!RemoteAsset:  sha256:b7a51410ee850e6af38d08a6e5d05ff345f661575b0f2c84c25955af380ee834
Source0:        https://codeload.github.com/junit-team/junit-framework/tar.gz/refs/tags/r%{version}#/junit-framework-r%{version}.tar.gz
#!RemoteAsset:  sha256:6faa6714bb8b6f857b1b3ed3b61cf910ebfdad93f2583279d3a4fd45655af9c5
Source1:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-commons/1.14.2/junit-platform-commons-1.14.2.pom
#!RemoteAsset:  sha256:936aa5a7b1df583973a3227fcbdb95ea74e31e1beb18ea86992ec90653f0a86a
Source2:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-engine/1.14.2/junit-platform-engine-1.14.2.pom
#!RemoteAsset:  sha256:0459fc35a3343ebfea78eb7932fa41ece76d832437035300b048e7a42e80e709
Source3:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-launcher/1.14.2/junit-platform-launcher-1.14.2.pom
#!RemoteAsset:  sha256:83059a0d1db0174b10620443d42a61d63fe2b27dc5f88319b25a2a819ee84de4
Source4:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-api/1.14.2/junit-platform-suite-api-1.14.2.pom
#!RemoteAsset:  sha256:16c4ac8c13d9269c1545b6a1cbb36e220d834141278dec9adda8bc7c0fccffa4
Source5:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-commons/1.14.2/junit-platform-suite-commons-1.14.2.pom
#!RemoteAsset:  sha256:37801229ea0ec38d41affd5e890d3cfe92478867afe5196e85a1466ce9f7417f
Source6:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-engine/1.14.2/junit-platform-suite-engine-1.14.2.pom
#!RemoteAsset:  sha256:6f4e8cb814e924a7311a554bd08117856fc519f38c04d11ee6f9a892bd9fedd2
Source7:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite/1.14.2/junit-platform-suite-1.14.2.pom
#!RemoteAsset:  sha256:88639944fd3b4e5e26c1fa7a708114ac8bc8727d70fa018977571dfafad2d09d
Source8:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-runner/1.14.2/junit-platform-runner-1.14.2.pom
#!RemoteAsset:  sha256:357bea0adf15e03ac2c8eadf2045b934250faf84809409963599bcf475deb338
Source9:        https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-api/5.14.2/junit-jupiter-api-5.14.2.pom
#!RemoteAsset:  sha256:da3fd80cc1e16225902880c3c1707f3b895a11da9c6233084a04b395c0e1fd01
Source10:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-engine/5.14.2/junit-jupiter-engine-5.14.2.pom
#!RemoteAsset:  sha256:0ae28b9bde4c5bd60255e09beef1915c07ef2f981d3b8f47c8b48879518916e6
Source11:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-params/5.14.2/junit-jupiter-params-5.14.2.pom
#!RemoteAsset:  sha256:28f033ecd8bb5b73889e7cff83b771cfebd177ca3498265af59f5858712fa046
Source12:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-migrationsupport/5.14.2/junit-jupiter-migrationsupport-5.14.2.pom
#!RemoteAsset:  sha256:2abca2be146e219d74da39806d298f7b65de187b9a99792ecedb845904de13dd
Source13:       https://maven.aliyun.com/repository/central/org/junit/vintage/junit-vintage-engine/5.14.2/junit-vintage-engine-5.14.2.pom
#!RemoteAsset:  sha256:e882bc8925bef49b289c6ae7fc670a774ce64f779eafd747b8aa3d8a8a867e3a
Source14:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter/5.14.2/junit-jupiter-5.14.2.pom
Source15:       reactor-pom.xml
Source16:       modules.list
# The upstream generator uses JTE. Its own unit tests require JUnit Jupiter.
#!RemoteAsset:  sha256:4e3736a04d7056452ac99e2b989bdd3d86bda279b8ed3d466ac4ee242b0be3ea
Source17:       https://codeload.github.com/casid/jte/tar.gz/refs/tags/%{jte_version}#/jte-%{jte_version}.tar.gz
Source18:       JRE.java
#!RemoteAsset:  sha256:9db6d3bde1bfd6a00c9ab99a2ad6e3674c90690257f1e0bb5ba3cdcb01cf96af
Source19:       https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-testkit/%{platform_version}/junit-platform-testkit-%{platform_version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Surefire, AssertJ and Mockito all depend on JUnit. The upstream test
# projects and Vintage test fixtures require those downstream artifacts.
BuildOption(build):  -j -f
BuildOption(build):  -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8
BuildRequires:  maven-local
BuildRequires:  javapackages-bootstrap
BuildRequires:  libxml2
BuildRequires:  mvn(com.univocity:univocity-parsers)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
BuildRequires:  mvn(org.opentest4j:opentest4j)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
JUnit Jupiter provides Java test APIs and execution, JUnit Platform discovers
and launches tests, and JUnit Vintage executes existing JUnit 4 suites.

%package testkit
Summary:        JUnit Platform Test Kit for testing engine and launcher integrations

%description testkit
The JUnit Platform Test Kit lets developers execute test plans and
assert the sequence of events produced by a test engine.

%prep
%autosetup -n junit-framework-r%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
install -pm 0644 %{SOURCE15} pom.xml
# AssertJ tests require Jupiter. Byte Buddy builds with ModuleMaker and
# Maven Plugin Tools, which also require Jupiter. Limit the bootstrap
# metadata to this pair so the Test Kit still uses the normal Maven plugins.
mkdir -p target/data/xmvn target/testkit-deps
{
    echo '<metadata><artifacts>'
    xmllint --xpath '/metadata/artifacts/artifact[
        (groupId="org.assertj" and artifactId="assertj-core") or
        (groupId="net.bytebuddy" and artifactId="byte-buddy")]' \
        %{_datadir}/javapackages-bootstrap/maven-metadata/javapackages-bootstrap.xml
    echo '</artifacts></metadata>'
} > target/testkit-deps/testkit.xml
sed "s@%{_datadir}/javapackages-bootstrap/maven-metadata@$PWD/target/testkit-deps@" \
    %{_datadir}/xmvn/configuration.xml > target/data/xmvn/configuration.xml

# Generate the public enum from the same template and YAML as Gradle.
# The generator stays outside the Maven reactor and the installed JARs.
tar -xf %{SOURCE17} jte-%{jte_version}/{jte,jte-extension-api,jte-runtime}/src/main/java
mkdir -p target/generator
find jte-%{jte_version} -name '*.java' > target/jte-sources
yaml=$(build-classpath snakeyaml)
javac -proc:none -cp "$yaml" -d target/generator @target/jte-sources %{SOURCE18}
java -cp "target/generator:$yaml" junitbuild.generator.model.JRE

# Reuse Gradle's published artifact POMs, preserving the module dependencies.
while read -r artifact release module_name; do
    case "$artifact" in '#'*) continue ;; esac
    install -pm 0644 "%{_sourcedir}/$artifact-$release.pom" "$artifact/pom.xml"
    install -Dpm 0644 LICENSE.md "$artifact/src/main/resources/META-INF/LICENSE.md"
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
%pom_add_dep com.univocity:univocity-parsers junit-jupiter-params

# Gradle's publication POMs mark implementation dependencies as runtime.
# Maven needs these APIs on the compile classpath for the suite sources.
%pom_xpath_set "pom:dependency[pom:artifactId='junit-platform-engine']/pom:scope" compile junit-platform-suite-commons
%pom_xpath_set "pom:dependency[pom:artifactId='junit-platform-suite-api']/pom:scope" compile junit-platform-suite-commons
%pom_xpath_set "pom:dependency[pom:artifactId='junit-platform-suite-commons']/pom:scope" compile junit-platform-suite-engine
%pom_xpath_set "pom:dependency[pom:artifactId='junit-platform-suite-commons']/pom:scope" compile junit-platform-runner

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

%pom_xpath_inject pom:manifestEntries '<Multi-Release>true</Multi-Release>' junit-platform-commons

%mvn_package :junit5-reactor __noinstall
%mvn_package :junit-platform-testkit testkit

%files testkit -f .mfiles-testkit
%license LICENSE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
