# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-archetype
Version:        3.2.1
Release:        %autorelease
Summary:        Maven plugin and packaging support for project templates
License:        Apache-2.0
URL:            https://github.com/apache/maven-archetype
VCS:            git:https://github.com/apache/maven-archetype.git
#!RemoteAsset:  sha256:edd5a82e56dd567f8e22abf6450577b98886812a4f0b385bcd54d17af2be897d
Source0:        https://codeload.github.com/apache/maven-archetype/tar.gz/refs/tags/maven-archetype-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.ivy:ivy)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-artifact-transfer)
BuildRequires:  mvn(org.apache.maven.shared:maven-invoker)
BuildRequires:  mvn(org.apache.maven.shared:maven-script-interpreter)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-aether-provider)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.apache.maven:maven-settings-builder)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.groovy:groovy-all)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interactivity-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.sonatype.aether:aether-impl)

%description
Maven Archetype defines the descriptors, catalog and packaging extension
for reusable project templates. Its plugin generates new Maven projects
from these templates.

%prep
%autosetup -n %{name}-%{name}-%{version}
install -pm 0644 %{SOURCE1} LICENSE
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin :maven-enforcer-plugin
# The antrun executions assemble test templates.
%pom_remove_plugin :maven-antrun-plugin archetype-common
# Plexus Velocity and the archetype API must use the same engine.
%pom_change_dep -r org.apache.velocity:velocity :velocity-engine-core
sed -i "s/[.]templateExists(/.resourceExists(/g" \
    archetype-common/src/main/java/org/apache/maven/archetype/generator/DefaultFilesetArchetypeGenerator.java
# Invoker 2 names non-interactive operation setInteractive(false).
plugin=maven-archetype-plugin/src/main/java/org/apache/maven/archetype
sed -i 's/[.]setBatchMode( true )/.setInteractive( false )/' "$plugin/mojos/IntegrationTestMojo.java"
# Adapt the parser and visitor to Velocity 2 as in Maven Archetype 3.3.
sed -i -e '/final boolean dumpNamespace = false;/,/dumpNamespace );/c\
                        org.apache.velocity.Template template = new org.apache.velocity.Template();\
                        template.setName( propertyName + ".default" );\
                        SimpleNode node = RuntimeSingleton.parse( new StringReader( defaultValue ), template );' \
    -e '/node.jjtAccept( new BaseVisitor()/,+1 { /^ *{$/a\
                            @Override\
                            public Object visit( org.apache.velocity.runtime.parser.node.ASTNegateNode node, Object data )\
                            {\
                                return node.childrenAccept( this, data );\
                            }
    }' "$plugin/ui/generation/DefaultArchetypeGenerationConfigurator.java"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
