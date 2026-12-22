# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsonschema-generator
Version:        4.38.0
Release:        %autorelease
Summary:        JSON Schema generation from Java types
License:        Apache-2.0
URL:            https://github.com/victools/jsonschema-generator
VCS:            git:https://github.com/victools/jsonschema-generator.git
#!RemoteAsset:  sha256:4352b2aff5dea4875d9e7a1fdea0eb3596a0345b9b7a701fe0eb791924151ee3
Source0:        https://codeload.github.com/victools/jsonschema-generator/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :jsonschema-module-jackson,:jsonschema-module-swagger-2

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml:classmate)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
The Victools generator builds JSON Schema documents from Java types and
their fields and methods. It includes support for Jackson and Swagger
annotations.

%prep
%autosetup
%pom_remove_plugin :nexus-staging-maven-plugin jsonschema-generator-bom
%pom_remove_plugin :maven-gpg-plugin jsonschema-generator-bom
%pom_change_dep org.slf4j:slf4j-api ::2 jsonschema-generator-parent
# Preserve the upstream module names without running the external
# Moditect tool on the packaged JARs.
for module in jsonschema-{generator,module-jackson,module-swagger-2}; do
    %pom_remove_plugin :maven-checkstyle-plugin "$module"
    %pom_remove_plugin :maven-source-plugin "$module"
    %pom_remove_plugin :maven-javadoc-plugin "$module"
    %pom_remove_plugin :moditect-maven-plugin "$module"
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin "$module" '
        <configuration>
            <archive>
                <manifestEntries>
                    <Automatic-Module-Name>${java.module.name}</Automatic-Module-Name>
                </manifestEntries>
            </archive>
        </configuration>'
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
