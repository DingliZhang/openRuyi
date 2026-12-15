# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           module-info
Version:        2.2
Release:        %autorelease
Summary:        Generate Java module descriptors from YAML and compiled classes
# The project inherits the Apache license from SmallRye. The POM contains
# a separate LGPL notice.
License:        Apache-2.0 AND LGPL-2.1-or-later
URL:            https://github.com/dmlloyd/module-info
VCS:            git:https://github.com/dmlloyd/module-info.git
#!RemoteAsset:  sha256:a24c3dd2d34a7d11d0599812417d54894b2124f69fee874516023dadf6009fed
Source0:        https://codeload.github.com/dmlloyd/module-info/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:20e50fe7aae3e56378ebf0417d9de904f55a0e61e4df315333e632a4d3555d95
Source2:        https://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dbootstrap

BuildRequires:  maven-local
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(io.smallrye:smallrye-build-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Module Info provides a command-line generator and a Maven plugin for
building module-info.class from a YAML descriptor and compiled classes.

%prep
%autosetup
cp -p %{SOURCE1} LICENSE-2.0.txt
cp -p %{SOURCE2} lgpl-2.1.txt
%pom_remove_plugin :central-publishing-maven-plugin
%pom_change_dep :maven-project org.apache.maven:maven-core
# This plugin does not use the SmallRye logging annotation processor.
%pom_add_plugin :maven-compiler-plugin . '
  <executions><execution><id>default-compile</id>
    <configuration combine.self="override"/>
  </execution></executions>'

# Keep the executable JAR and JPMS entry point with system dependencies.
%pom_remove_plugin :maven-shade-plugin
deps=$(xmvn-resolve org.ow2.asm:asm org.ow2.asm:asm-tree org.ow2.asm:asm-analysis \
    com.beust:jcommander org.yaml:snakeyaml | sed 's|^|file:|' | paste -sd ' ')
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive" \
    "<manifestEntries><Class-Path>$deps</Class-Path></manifestEntries>"
sed -i '/^# these packages are private/,$d' src/main/java/module-info.yml
cat >>src/main/java/module-info.yml <<'YAML'
requires:
  - module: org.objectweb.asm
  - module: org.objectweb.asm.tree
  - module: org.objectweb.asm.tree.analysis
  - module: jcommander
  - module: org.yaml.snakeyaml
YAML

# Use the freshly compiled CLI to generate the plugin's own descriptor
# during process-classes. This avoids requiring a prior copy of the plugin.
%pom_add_plugin org.codehaus.mojo:exec-maven-plugin . '
  <executions><execution>
    <id>generate-module-info</id>
    <phase>process-classes</phase>
    <goals><goal>java</goal></goals>
    <configuration>
      <mainClass>io.github.dmlloyd.moduleinfo.ModuleInfoCreator</mainClass>
      <arguments>
        <argument>--module-info-yml=${project.build.sourceDirectory}/module-info.yml</argument>
        <argument>--class-path=${project.build.outputDirectory}</argument>
        <argument>--output-dir=${project.build.outputDirectory}</argument>
        <argument>--module-version=${project.version}</argument>
        <argument>--add-exports=false</argument>
      </arguments>
    </configuration>
  </execution></executions>'

%files -f .mfiles
%doc README.adoc
%license LICENSE-2.0.txt lgpl-2.1.txt

%changelog
%autochangelog
