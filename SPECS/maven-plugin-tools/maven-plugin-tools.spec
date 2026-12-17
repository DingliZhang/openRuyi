# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The optional tests depend on tools built with this plugin. Re-enable
# them with --with extra_unit_tests after the downstream stack is built.
%bcond extra_unit_tests 0

Name:           maven-plugin-tools
Version:        3.9.0
Release:        %autorelease
Summary:        Tools for generating Maven plugin descriptors
License:        Apache-2.0
URL:            https://maven.apache.org/plugin-tools/
VCS:            git:https://github.com/apache/maven-plugin-tools.git
#!RemoteAsset:  sha256:cd6aecc881ea3cc28d8d31f1db42d84dc124672dd2d98c0758fd879f5d77c982
Source0:        https://archive.apache.org/dist/maven/plugin-tools/%{name}-%{version}-source-release.zip
Source1:        GeneratePluginDescriptor.java
BuildArch:      noarch
BuildSystem:    maven

# Use the Maven report interface in the initial plugin build.
Patch2000:      2000-test-reports-with-the-maven-api.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :maven-plugin-plugin
BuildOption(build):  -am

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:39)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  unzip
BuildRequires:  javapackages-tools
BuildRequires:  mvn(aopalliance:aopalliance)
BuildRequires:  mvn(com.github.jtidy:jtidy)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.codehaus.plexus:plexus-testing)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jsoup:jsoup)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%if %{with extra_unit_tests}
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-impl)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.xmlunit:xmlunit-legacy)
%endif

%description
Maven Plugin Tools generates plugin descriptors and help commands from
Mojo annotations and source metadata.

%prep
%autosetup -N

%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin
generators=maven-plugin-tools-generators
plugin=maven-plugin-plugin

# The Maven lifecycle requires an existing descriptor plugin for its own
# maven-plugin packaging. Build the Java code first and generate the
# descriptor through those freshly compiled extractors and generator.
%pom_xpath_set pom:project/pom:packaging jar "$plugin"
%pom_remove_plugin :maven-enforcer-plugin "$plugin"
%pom_remove_plugin :maven-plugin-plugin "$plugin"
%pom_remove_plugin :maven-source-plugin maven-plugin-tools-annotations

processor_path=$(xmvn-resolve -c org.eclipse.sisu:org.eclipse.sisu.inject javax.inject:javax.inject)
for module in "$generators" maven-plugin-tools-api maven-plugin-tools-java maven-plugin-tools-annotations "$plugin"; do
    %pom_remove_plugin -f org.eclipse.sisu:sisu-maven-plugin "$module"
    %pom_remove_plugin -f org.apache.rat:apache-rat-plugin "$module"
    %pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin "$module" \
        "<configuration>
          <annotationProcessors><annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor></annotationProcessors>
          <compilerArgs><arg>-processorpath</arg><arg>$processor_path</arg></compilerArgs>
        </configuration>"
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

# Only the Invoker integration projects use Maven Script.
%pom_remove_dep :maven-script-ant "$plugin"
%pom_remove_dep :maven-script-beanshell "$plugin"

# Use the ASM API declared in the module POM.
sed -i 's/net.bytebuddy.jar.asm.Opcodes/org.objectweb.asm.Opcodes/' \
    maven-plugin-tools-annotations/src/test/java/org/apache/maven/tools/plugin/extractor/annotations/ClassVersionComparatorTest.java

%if %{with extra_unit_tests}
%pom_change_dep xmlunit:xmlunit org.xmlunit:xmlunit-legacy maven-plugin-tools-java
%else
# The reporting implementation and test harness depend on this plugin.
# Test the same report lookup against the interfaces available at this stage.
%pom_remove_dep :maven-reporting-impl "$generators"
%pom_remove_dep :maven-plugin-testing-harness "$generators"
test_sources=$generators/src/test/java/org/apache/maven/tools/plugin/generator
sed -i 's/\r$//' "$test_sources/GeneratorUtilsTest.java" "$test_sources/stubs/MavenReportStub.java"
%autopatch -p1
# Mockito and AssertJ depend on Byte Buddy and Shade. XMLUnit needs Bnd.
# Both plugin chains use the descriptor generator built here.
%pom_remove_dep :mockito-core maven-plugin-tools-annotations
%pom_remove_dep :assertj-core maven-plugin-tools-annotations
%pom_xpath_inject "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <testExcludes>
    <testExclude>**/JavaAnnotationsMojoDescriptorExtractorTest.java</testExclude>
    <testExclude>**/DefaultMojoAnnotationsScannerTest.java</testExclude>
  </testExcludes>' maven-plugin-tools-annotations
%pom_remove_dep xmlunit:xmlunit maven-plugin-tools-java
%pom_xpath_inject "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
  <testExcludes>
    <testExclude>**/JavaMojoDescriptorExtractorTest.java</testExclude>
  </testExcludes>' maven-plugin-tools-java
%endif

# Use the Velocity 2 engine to render the upstream help source templates.
%pom_change_dep org.apache.velocity:velocity org.apache.velocity:velocity-engine-core:2.4.1 "$generators"
%pom_xpath_remove "pom:project/pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.apache.velocity' and pom:artifactId='velocity']"
%pom_xpath_set "pom:project/pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.codehaus.plexus' and pom:artifactId='plexus-velocity']/pom:version" 2.0
%pom_change_dep net.sf.jtidy:jtidy com.github.jtidy:jtidy "$generators"
%pom_remove_dep :maven-plugin-tools-ant "$plugin"
%pom_remove_dep :maven-plugin-tools-beanshell "$plugin"

sed -i 's/\r$//' README.md

%build -a
modules=maven-plugin-annotations/target/classes
for module in maven-plugin-tools-api maven-plugin-tools-annotations maven-plugin-tools-java maven-plugin-tools-generators maven-plugin-plugin; do
    modules="$modules:$module/target/classes"
done
# Limit descriptor generation to the dependencies of the extractor and
# its Maven container. Loading every installed JAR can select a stale plugin.
installed_jars=$(build-classpath \
    maven-lib maven-resolver maven-wagon maven-reporting-api maven-shared-utils \
    sisu google-guice guava-32 aopalliance jakarta-inject-1 jakarta-annotations-api-1 \
    plexus-classworlds plexus-utils-3 plexus-containers plexus-interpolation \
    plexus-archiver plexus-io plexus-languages plexus-velocity plexus-xml \
    objectweb-asm qdox jsoup jtidy velocity-engine slf4j-1.7/slf4j-api \
    apache-commons-io apache-commons-lang httpcomponents-client-4 httpcomponents-core-4)
java --class-path "$modules:$installed_jars" %{SOURCE1} maven-plugin-plugin %{version}
jar --update --file maven-plugin-plugin/target/maven-plugin-plugin-%{version}.jar \
    -C maven-plugin-plugin/target/classes META-INF/maven
%pom_xpath_set pom:project/pom:packaging maven-plugin maven-plugin-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
