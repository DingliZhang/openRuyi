# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond annotations_only 0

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
# Build the descriptor goal before Velocity, JTidy, and the reporting stack.
# https://github.com/apache/maven-plugin-tools/tree/maven-plugin-tools-3.9.0
Patch0:         2000-stage-descriptor-generator.patch
BuildArch:      noarch
BuildSystem:    maven

%if %{with annotations_only}
BuildOption(build):  -j -- -pl :maven-plugin-annotations -am
%else
BuildOption(build):  -j -f -- -pl :maven-plugin-plugin -am
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:39)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  unzip
%if %{without annotations_only}
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.jsoup:jsoup)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%endif

%description
Maven Plugin Tools generates plugin descriptors from Mojo annotations
and source metadata. The candidate build establishes the descriptor goal
with the upstream Java annotation and Javadoc extractors.

%prep
%autosetup -N

%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin
%if %{without annotations_only}
generators=maven-plugin-tools-generators
plugin=maven-plugin-plugin
generator_sources="$generators/src/main/java/org/apache/maven/tools/plugin/generator"
sed -i 's/\r$//' "$generator_sources/GeneratorUtils.java" "$generator_sources/PluginDescriptorFilesGenerator.java"
%autopatch -p1

# The Maven lifecycle requires an existing descriptor plugin for its own
# maven-plugin packaging. Build the Java code first and generate the
# descriptor through those freshly compiled extractors and generator.
%pom_xpath_set pom:project/pom:packaging jar "$plugin"
%pom_remove_plugin :maven-enforcer-plugin "$plugin"
%pom_remove_plugin :maven-plugin-plugin "$plugin"
%pom_remove_plugin :maven-source-plugin maven-plugin-tools-annotations
%pom_xpath_remove -f "pom:execution[pom:goals/pom:goal='test-jar']" maven-plugin-tools-annotations

for module in "$generators" maven-plugin-tools-api maven-plugin-tools-java maven-plugin-tools-annotations "$plugin"; do
    %pom_xpath_remove -f "pom:project/pom:dependencies/pom:dependency[pom:scope='test']" "$module"
    %pom_xpath_remove -f "pom:project/pom:dependencies/pom:dependency[pom:artifactId='plexus-velocity']" "$module"
    %pom_remove_plugin -f org.eclipse.sisu:sisu-maven-plugin "$module"
    %pom_remove_plugin -f org.apache.rat:apache-rat-plugin "$module"
    %pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin "$module" \
        '<configuration><annotationProcessors><annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor></annotationProcessors><annotationProcessorPaths><path><groupId>org.eclipse.sisu</groupId><artifactId>org.eclipse.sisu.inject</artifactId><version>1.0.0</version></path><path><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1</version></path></annotationProcessorPaths></configuration>'
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

# Help and site report generation are restored with the full toolchain.
%pom_remove_dep org.apache.velocity:velocity "$generators"
%pom_remove_dep net.sf.jtidy:jtidy "$generators"
%pom_remove_dep :maven-plugin-tools-ant "$plugin"
%pom_remove_dep :maven-plugin-tools-beanshell "$plugin"
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" \
    '<excludes><exclude>**/PluginHelpGenerator.java</exclude><exclude>**/PluginXdocGenerator.java</exclude></excludes>' "$generators"
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" \
    '<excludes><exclude>**/HelpGeneratorMojo.java</exclude></excludes>' "$plugin"
%endif

%if %{without annotations_only}
%build -a
modules=maven-plugin-annotations/target/classes
for module in maven-plugin-tools-api maven-plugin-tools-annotations maven-plugin-tools-java maven-plugin-tools-generators maven-plugin-plugin; do
    modules="$modules:$module/target/classes"
done
installed_jars=$(find %{_javadir} -type f -name '*.jar' -print | LC_ALL=C sort | paste -sd :)
java --class-path "$modules:$installed_jars" %{SOURCE1} maven-plugin-plugin %{version}
jar --update --file maven-plugin-plugin/target/maven-plugin-plugin-%{version}.jar \
    -C maven-plugin-plugin/target/classes META-INF/maven
%pom_xpath_set pom:project/pom:packaging maven-plugin maven-plugin-plugin
%endif

%check
jar tf maven-plugin-annotations/target/maven-plugin-annotations-%{version}.jar > maven-plugin-annotations/target/jar-contents
grep -Fx 'org/apache/maven/plugins/annotations/Mojo.class' maven-plugin-annotations/target/jar-contents
grep -Fx 'org/apache/maven/plugins/annotations/Parameter.class' maven-plugin-annotations/target/jar-contents
%if %{without annotations_only}
unzip -p maven-plugin-plugin/target/maven-plugin-plugin-%{version}.jar META-INF/maven/plugin.xml > maven-plugin-plugin/target/plugin.xml
grep -F '<goal>descriptor</goal>' maven-plugin-plugin/target/plugin.xml
grep -F 'org.apache.maven.plugin.plugin.DescriptorGeneratorMojo' maven-plugin-plugin/target/plugin.xml
%endif

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
