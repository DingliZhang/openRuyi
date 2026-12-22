# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.5.0
%global jte_version 3.2.4

Name:           junit
Version:        6.1.3
Release:        %autorelease
Summary:        JUnit Jupiter, Platform, and Vintage Java test framework
License:        EPL-2.0
URL:            https://github.com/junit-team/junit-framework
VCS:            git:https://github.com/junit-team/junit-framework.git
#!RemoteAsset:  sha256:f5a6c56c1575bf9f51313d89b3e2901a7be0dd3073ac14792838952c58853ae4
Source0:        https://codeload.github.com/junit-team/junit-framework/tar.gz/refs/tags/r%{version}#/junit-framework-r%{version}.tar.gz
#!RemoteAsset:  sha256:a5a3a1aec96113b1e953545c3d8c5117ff0220c56f7293c6fff7d35b1cd37c14
Source1:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-commons/%{version}/junit-platform-commons-%{version}.pom
#!RemoteAsset:  sha256:5194dad25d878985646a49df71bd985e8d2dd4c6b6765717093ac8a31bdb32e4
Source2:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-engine/%{version}/junit-platform-engine-%{version}.pom
#!RemoteAsset:  sha256:2daf3b4360ba9e07344210ccf29b6be9703d0abc66de4121f65d90119fe996ca
Source3:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-launcher/%{version}/junit-platform-launcher-%{version}.pom
#!RemoteAsset:  sha256:5e81d93a48869c58631bd967818cb530afd345137fc5e079f8a14914c41a8bbf
Source4:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-api/%{version}/junit-platform-suite-api-%{version}.pom
#!RemoteAsset:  sha256:6ed31c56cf98efe0b5d172f1bf7b4e74a50eb66b745c71cd3379a2ede897dd45
Source5:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite-engine/%{version}/junit-platform-suite-engine-%{version}.pom
#!RemoteAsset:  sha256:aa3fabb0db9cacdd1201ae4f4eee14a92df7ee9600675ec0191937e1dd289683
Source6:        https://maven.aliyun.com/repository/central/org/junit/platform/junit-platform-suite/%{version}/junit-platform-suite-%{version}.pom
#!RemoteAsset:  sha256:a9d6347da0329bf118e9878617e50b5537eb9ec3c5fcd08852650713832d1ac1
Source7:        https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-api/%{version}/junit-jupiter-api-%{version}.pom
#!RemoteAsset:  sha256:051fc65d97c15e7cd646831368af8afec590b008c804d293aff114c74a1e2530
Source8:        https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-engine/%{version}/junit-jupiter-engine-%{version}.pom
#!RemoteAsset:  sha256:10f7e85b5ce53014c946b14c750b09097bed1892ecaf2cea05d12aab6e8677d2
Source9:        https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-params/%{version}/junit-jupiter-params-%{version}.pom
#!RemoteAsset:  sha256:44cd3fdee9283d7b2e6a0990e518fe1e55df911879b04a3fc6bba1e86f14fc19
Source10:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter-migrationsupport/%{version}/junit-jupiter-migrationsupport-%{version}.pom
#!RemoteAsset:  sha256:1e16275273bc5bbee2a248f563f977d4177203a1624a7992cb842af0d800078b
Source11:       https://maven.aliyun.com/repository/central/org/junit/vintage/junit-vintage-engine/%{version}/junit-vintage-engine-%{version}.pom
#!RemoteAsset:  sha256:ebfffb41861ab1ccc989de2c9c2d11924e5ddded2728b053f5f2fddc8409c0e1
Source12:       https://maven.aliyun.com/repository/central/org/junit/jupiter/junit-jupiter/%{version}/junit-jupiter-%{version}.pom
Source15:       reactor-pom.xml
Source16:       modules.list
# The upstream generator uses JTE. Its own unit tests require JUnit Jupiter.
#!RemoteAsset:  sha256:e806d2945ea46b7b2cf9fa94c3f29676d488750094567ad114a13d4ea69c7b9b
Source17:       https://codeload.github.com/casid/jte/tar.gz/refs/tags/%{jte_version}#/jte-%{jte_version}.tar.gz
Source18:       JRE.java
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:eed3e0c994d7588d27f74e80c5623a97118006d78ed2c5bb756af97903815a27
Source19:       https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
BuildArch:      noarch
BuildSystem:    maven

# Surefire, AssertJ and Mockito all depend on JUnit. The upstream test
# projects and Vintage test fixtures require those downstream artifacts.
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
%if %{with bootstrap}
BuildOption(build):  -Dmaven.repo.local=$PWD/bootstrap-repo
%endif
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(de.siegmar:fastcsv)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.junit:junit-bom:pom:%{version})
BuildRequires:  mvn(org.opentest4j:opentest4j)
BuildRequires:  mvn(org.yaml:snakeyaml)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
%endif

%description
JUnit Jupiter provides Java test APIs and execution, JUnit Platform discovers
and launches tests, and JUnit Vintage executes existing JUnit 4 suites.

%prep
%autosetup -n junit-framework-r%{version}
%if %{with bootstrap}
unzip -q %{SOURCE19} 'kotlinc/lib/*'
# Coroutines needs JUnit to build. Use the compiler's own copy solely
# for the optional Kotlin entry points in junit-platform-commons.
coroutines=kotlinc/lib/kotlinx-coroutines-core-jvm.jar
coroutines_version=$(unzip -p "$coroutines" META-INF/kotlinx_coroutines_core.version)
test -n "$coroutines_version"
install -Dpm 0644 "$coroutines" \
    "bootstrap-repo/org/jetbrains/kotlinx/kotlinx-coroutines-core-jvm/$coroutines_version/kotlinx-coroutines-core-jvm-$coroutines_version.jar"
%else
coroutines_version=any
%endif
install -pm 0644 %{SOURCE15} pom.xml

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
            <Implementation-Version>$release</Implementation-Version>
            <Specification-Version>$release</Specification-Version>
          </manifestEntries>
        </archive>
      </configuration>
    </plugin>
  </plugins>
</build>" "$artifact"
done < %{SOURCE16}

# Preserve the named modules required for cross-package sealed interfaces.
# FastCSV is installed as a separate module on the module path.
%pom_add_dep de.siegmar:fastcsv junit-jupiter-params
sed -i '/^module .*{/a\    requires de.siegmar.fastcsv;' junit-jupiter-params/src/main/java/module-info.java
%pom_add_dep org.jetbrains.kotlin:kotlin-stdlib:any:provided junit-jupiter-api
%pom_xpath_set "pom:dependency[pom:artifactId='junit-jupiter-engine']/pom:scope" compile junit-jupiter
%pom_xpath_set "pom:dependency[pom:artifactId='junit-platform-suite-engine']/pom:scope" compile junit-platform-suite
%pom_xpath_set "pom:dependency[pom:artifactId='junit-platform-launcher']/pom:scope" compile junit-platform-suite-engine
# The Kotlin integration is loaded only when the target application uses it.
%pom_add_dep org.jetbrains.kotlin:kotlin-stdlib:any:provided junit-platform-commons
%pom_add_dep org.jetbrains.kotlin:kotlin-reflect:any:provided junit-platform-commons
%pom_add_dep org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:${coroutines_version}:provided junit-platform-commons
%mvn_package :junit-reactor __noinstall

%build -a
%if %{with bootstrap}
compiler=(java -Xmx2g -XX:ActiveProcessorCount=4 -cp "$PWD/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
cp=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains.kotlin:kotlin-reflect \
    org.apiguardian:apiguardian-api org.opentest4j:opentest4j org.jspecify:jspecify)
cp="$cp:junit-platform-commons/target/classes:junit-jupiter-api/target/classes"
for part in junit-jupiter-api junit-jupiter-params; do
    "${compiler[@]}" -no-stdlib -no-reflect -jvm-target 17 -module-name "$part" \
        -cp "$cp:$part/target/classes" -d "$part/target/kotlin" "$part/src/main/kotlin"
    jar --update --file "$part/target/$part-%{version}.jar" -C "$part/target/kotlin" .
done

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
