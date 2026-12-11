# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The first build supplies Shade to Byte Buddy and the XMLUnit test libraries.
%bcond extra_unit_tests 0

Name:           maven-shade-plugin
Version:        3.6.2
Release:        %autorelease
Summary:        Maven plugin for repackaging and relocating Java classes
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-shade-plugin/
VCS:            git:https://github.com/apache/maven-shade-plugin.git
#!RemoteAsset:  sha256:70b151f89c6e9d1d53930e9579e43c75f27bc5bddfda34311474f710253c3ef7
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
# The release sources contain Maven Plugin Tools-generated HelpMojo.java.
#!RemoteAsset:  sha256:e1ded995af4889efb90307eace531c0db05bbab24dfa7cd16fc1dad9c448fe79
Source1:        https://maven.aliyun.com/repository/central/org/apache/maven/plugins/%{name}/%{version}/%{name}-%{version}-sources.jar
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:47)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.vafer:jdependency)
BuildRequires:  unzip
%if %{with extra_unit_tests}
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.xmlunit:xmlunit-legacy)
%endif

%description
The Maven Shade Plugin assembles JARs, relocates class names, and merges
resources such as service descriptors.

%prep
%autosetup

# Retain the upstream help goal when the offline descriptor tools lack helpmojo.
unzip -q %{SOURCE1} "org/apache/maven/plugins/maven_shade_plugin/HelpMojo.java" -d src/main/java
sed -i '/^    <plugins>$/a      <plugin><artifactId>maven-plugin-plugin</artifactId><executions><execution><id>generate-helpmojo</id><phase>none</phase></execution></executions></plugin>' pom.xml

%pom_remove_plugin org.eclipse.sisu:sisu-maven-plugin
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . \
    '<configuration><proc>full</proc><annotationProcessors><annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor></annotationProcessors><annotationProcessorPaths><path><groupId>org.eclipse.sisu</groupId><artifactId>org.eclipse.sisu.inject</artifactId><version>1.0.0</version></path><path><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1</version></path></annotationProcessorPaths></configuration>'

%if %{without extra_unit_tests}
# These test classes use the Mockito, XMLUnit, or Plugin Testing APIs.
%pom_remove_dep org.apache.maven.plugin-testing:maven-plugin-testing-harness
%pom_remove_dep org.mockito:mockito-core
%pom_remove_dep org.xmlunit:xmlunit-legacy
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" \
    '<testExcludes><testExclude>**/DefaultShaderTest.java</testExclude><testExclude>**/ShadeMojoTest.java</testExclude><testExclude>**/SimpleFilterTest.java</testExclude><testExclude>**/MinijarFilterTest.java</testExclude><testExclude>**/ComponentsXmlResourceTransformerTest.java</testExclude></testExcludes>'
%endif

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml > target/plugin.xml
grep -F '<goal>shade</goal>' target/plugin.xml
grep -F "<goal>help</goal>" target/plugin.xml
unzip -t target/%{name}-%{version}.jar META-INF/maven/org.apache.maven.plugins/%{name}/plugin-help.xml
unzip -p target/%{name}-%{version}.jar META-INF/sisu/javax.inject.Named > target/sisu-index
grep -Fx org.apache.maven.plugins.shade.DefaultShader target/sisu-index
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
