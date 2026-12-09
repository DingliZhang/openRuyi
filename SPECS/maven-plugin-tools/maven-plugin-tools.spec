# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the plugin with the Maven plugins it needs to build itself.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           maven-plugin-tools
Version:        3.9.0
Release:        %autorelease
Summary:        Tools for generating Maven plugin descriptors
License:        Apache-2.0
URL:            https://maven.apache.org/plugin-tools/
VCS:            git:https://github.com/apache/maven-plugin-tools.git
# Use the same prepared upstream sources as the Maven bootstrap toolchain.
#!RemoteAsset:  sha256:bd5dc687fb3e3c92e64d68fe560be9d22c71d31c45a1064d11a531383be1a4d6
Source0:        %{fedora_source}/maven-plugin-tools.tar.zst/sha512/7fa6e3bd59dd93836bbbd71630422f7781dac9a448976058f239e777996c4f89f6016e77524651f64bd0eefa55ae159785faad958c5df26e1de53d9a4c7fb9a4/maven-plugin-tools.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Patch2000:      2000-disable-help-mojo-generation.patch
Patch2001:      2001-remove-dependency-on-jtidy.patch
Patch2002:      2002-disable-reporting.patch
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(net.sf.jtidy:jtidy)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-tools-ant)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-tools-beanshell)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-impl)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.velocity:velocity)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-i18n)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.jsoup:jsoup)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%endif

%description
Maven Plugin Tools generates plugin descriptors from Maven Mojo
annotations and source metadata.

%prep
%autosetup -p1 -n downstream/%{name}
cp -p %{SOURCE1} LICENSE-2.0.txt

%pom_disable_module maven-script
%pom_disable_module maven-plugin-report-plugin
%pom_remove_dep -r :maven-reporting-impl
%pom_remove_dep -r :maven-reporting-api
%pom_remove_dep -r :plexus-velocity
%pom_remove_dep -r :velocity
%pom_remove_dep -r :jtidy
%pom_remove_dep :maven-plugin-tools-ant maven-plugin-plugin
%pom_remove_dep :maven-plugin-tools-beanshell maven-plugin-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_xpath_remove "pom:execution[pom:id='generated-helpmojo']" maven-plugin-plugin
rm maven-plugin-tools-generators/src/main/java/org/apache/maven/tools/plugin/generator/PluginXdocGenerator.java

%build
%mvn_build -j -f
install -d target/sisu-meta/META-INF/sisu
cat > target/sisu-meta/META-INF/sisu/javax.inject.Named <<'EOF'
org.apache.maven.tools.plugin.extractor.javadoc.JavaJavadocMojoDescriptorExtractor
EOF
jar uf maven-plugin-tools-java/target/maven-plugin-tools-java-%{version}.jar \
    -C target/sisu-meta META-INF/sisu/javax.inject.Named

%install
%mvn_install
jar uf %{buildroot}%{_javadir}/maven-plugin-tools/maven-plugin-tools-java.jar \
    -C target/sisu-meta META-INF/sisu/javax.inject.Named

%check
jar tf maven-plugin-plugin/target/maven-plugin-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
