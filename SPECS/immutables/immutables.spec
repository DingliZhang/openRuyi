# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           immutables
Version:        2.12.3
Release:        %autorelease
Summary:        Java annotation processor for immutable value classes
License:        Apache-2.0
URL:            https://immutables.github.io/
VCS:            git:https://github.com/immutables/immutables.git
#!RemoteAsset:  sha256:f708d6649b09b2f6bff7dde14154c948ad657ae9f5f854d78573180f59771771
Source0:        https://codeload.github.com/immutables/immutables/tar.gz/refs/tags/%{version}#/immutables-%{version}.tar.gz
%if %{with bootstrap}
# Upstream processor used only to generate this release's Java sources.
#!RemoteAsset:  sha256:d4b7e3ddfe415d61cd75a145771319ccfcbbdbff6f462b2d38d6f1b3b27b9706
Source1:        https://maven.aliyun.com/repository/central/org/immutables/value/%{version}/value-%{version}.jar
%endif
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -i
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.eclipse.jdt:ecj)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.parboiled:parboiled-java)
%if %{without bootstrap}
BuildRequires:  mvn(org.immutables:value)
%endif

%description
Immutables generates immutable Java implementations, builders and
related boilerplate from annotated Java types.

%package annotations
Summary:        Value annotations for Immutables

%description annotations
The annotations can be used without adding the processor to the
application class path.

%prep
%autosetup
%pom_xpath_remove "pom:modules/pom:module[not(.='generator' or .='trees' or .='generator-processor' or .='metainf' or .='mirror' or .='value-annotations' or .='value-processor' or .='value')]"
%pom_xpath_remove pom:dependencyManagement
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :maven-source-plugin value-annotations
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"

# Use the compiler symbols of the build JDK.
%pom_remove_dep com.google.errorprone:javac generator
%pom_xpath_remove pom:properties/pom:maven.compiler.release
%pom_xpath_inject "pom:configuration/pom:compilerArgs" '<arg>-XDignore.symbol.file</arg><arg>-proc:full</arg>'

# Use this checkout's tree model and service annotation. The first two
# processors have to register themselves before the service processor exists.
%pom_remove_dep :value generator-processor trees value-processor
%pom_add_dep org.immutables:value-annotations:%{version}:provided generator-processor
%pom_add_dep org.immutables:value-annotations:%{version}:provided value-processor
%pom_remove_dep :metainf generator-processor metainf
%pom_xpath_set -r "pom:dependency[contains(pom:version,'retro.version')]/pom:version" %{version}
%pom_remove_plugin :maven-shade-plugin metainf
# The upstream fork uses dollar signs to hide relocated implementation
# classes from completion. Use ordinary private packages with Apache Shade.
%pom_xpath_remove "pom:execution[pom:id='annotations']" value
%pom_xpath_set pom:configuration/pom:createSourcesJar false value
sed -i '/<shadedPattern>/s/[$]//g' value/pom.xml
%pom_xpath_set "pom:plugin[pom:artifactId='maven-shade-plugin']/pom:groupId" org.apache.maven.plugins value
%pom_xpath_set "pom:plugin[pom:artifactId='maven-shade-plugin']/pom:version" any value
install -Dpm 0644 metainf/src/org/immutables/metainf/Metainf.java \
    generator-processor/src/org/immutables/metainf/Metainf.java
for module in generator-processor metainf; do
    mkdir -p "$module/src/META-INF/services"
    echo "org.immutables.$(basename "$module" -processor).processor.Processor" \
        > "$module/src/META-INF/services/javax.annotation.processing.Processor"
done

%pom_xpath_inject "pom:configuration/pom:compilerArgs" \
    '<arg>-processor</arg><arg>org.immutables.generator.processor.Processor</arg>' metainf

# The template parser and value processor both use generated immutable
# classes. Limit the seed to the compiler's processor path.
%if %{with bootstrap}
seed=%{SOURCE1}
%else
seed=$(build-classpath immutables/value)
%endif
tools=$(build-classpath guava-32 jsr305 objectweb-asm parboiled)
processors=$seed:$tools
for module in generator generator-processor metainf mirror trees value-annotations; do
    processors=$processors:$PWD/$module/target/classes
done
%pom_xpath_inject "pom:configuration/pom:compilerArgs" \
    "<arg>-processorpath</arg><arg>$seed</arg>" generator-processor
%pom_xpath_inject "pom:configuration/pom:compilerArgs" \
    "<arg>-processorpath</arg><arg>$processors</arg>" value-processor

%mvn_package :value-annotations annotations
%mvn_alias org.immutables:value-annotations:jar:: org.immutables:value:jar:annotations:

%build -a
# Install the dependency-reduced POM for the self-contained processor.
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -DrequiresJava=8 value-annotations/pom.xml value-annotations/target/value-annotations-%{version}.jar
%mvn_artifact -DrequiresJava=8 value/dependency-reduced-pom.xml value/target/value-%{version}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%files annotations -f .mfiles-annotations
%license LICENSE

%changelog
%autochangelog
