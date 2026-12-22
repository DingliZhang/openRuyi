# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sundrio
Version:        0.400.1
Release:        %autorelease
Summary:        Java annotation processors and code generators
License:        Apache-2.0
URL:            https://github.com/sundrio/sundrio
VCS:            git:https://github.com/sundrio/sundrio.git
#!RemoteAsset:  sha256:9f938ec9e63d318451e3c7782f50238224f4baa01a5e20f546197e5166bdd671
Source0:        https://codeload.github.com/sundrio/sundrio/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dformat.skip=true
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :builder-annotations,:transform-annotations,:sundr-codegen-velocity-nodeps

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  unzip

%description
Sundrio provides Java models, adapters, builder and transformation
annotations, and a template-based generator for fluent interfaces.

%prep
%autosetup
# The OpenRewrite BOM is used only by the separate Mockito migration recipes.
%pom_disable_module rewrite
%pom_remove_dep org.openrewrite:rewrite-bom
# The builder's invoker runs the integration-test projects.
%pom_remove_plugin :maven-invoker-plugin annotations/builder
%pom_change_dep jakarta.validation:jakarta.validation-api ::3 annotations/builder

# Derive the directive set from the installed Velocity API before relocation.
directives=org/apache/velocity/runtime/defaults/directive.properties
unzip -p "$(xmvn-resolve org.apache.velocity:velocity-engine-core)" "$directives" > directive.properties
for pair in velocity-nodeps:deps apt:shaded; do
    package=${pair#*:}
    sed "s/=org.apache./=io.sundr.$package.org.apache./" directive.properties \
        > "codegen/${pair%%:*}/src/main/resources/io/sundr/$package/$directives"
done

# Use Velocity 2 and its SLF4J logging facade.
%pom_change_dep org.apache.velocity:velocity org.apache.velocity:velocity-engine-core:any codegen/velocity
%pom_add_dep org.slf4j:slf4j-api codegen/velocity-nodeps
sed -i -e '/SystemLogChute/d' \
    -e '/setProperty(RuntimeConstants.UBERSPECT_CLASSNAME/a\    this.velocityEngine.setProperty(RuntimeConstants.CONVERSION_HANDLER_CLASS, org.apache.velocity.util.introspection.TypeConversionHandlerImpl.class.getName());' \
    -e 's/RuntimeConstants.RESOURCE_LOADER,/RuntimeConstants.RESOURCE_LOADERS,/' \
    -e 's/string.resource.loader.class/resource.loader.string.class/' \
    codegen/velocity/src/main/java/io/sundr/codegen/velocity/VelocityRenderer.java
sed -i -e 's|<artifact>org.apache.velocity:velocity</artifact>|<artifact>org.apache.velocity:velocity-engine-core</artifact>|' \
    -e 's|<include>commons-lang:\*</include>|<include>org.apache.commons:commons-lang3</include>|' \
    codegen/velocity-nodeps/pom.xml

%files -f .mfiles
%doc readme.md
%license LICENSE

%changelog
%autochangelog
