# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           antlr4-4.9.3
Version:        4.9.3
Release:        %autorelease
Summary:        ANTLR %{version} parser runtime and Maven parent
License:        BSD-3-Clause
URL:            https://www.antlr.org/
VCS:            git:https://github.com/antlr/antlr4.git
#!RemoteAsset:  sha256:efe4057d75ab48145d4683100fec7f77d7f87fa258707330cadd1f8e6f7eecae
Source0:        https://codeload.github.com/antlr/antlr4/tar.gz/refs/tags/%{version}#/antlr4-%{version}.tar.gz
Source1:        RuntimeXPathCheck.java
BuildArch:      noarch
BuildSystem:    maven

# The Java runtime builds before the grammars in the tool and plugin reactor.
BuildOption(build):  -j -- -pl :antlr4-runtime -am

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:9)
BuildRequires:  unzip

%description
The ANTLR Java runtime provides tokens, prediction and parse trees for
ANTLR-generated parsers. Its Maven version is kept distinct so parsers can
select the runtime from the release that generated them.

%prep
%autosetup -n antlr4-%{version}

# The upstream release tag retains tomorrow's reactor version in its POMs.
# The Java runtime and release tag both identify the release as 4.9.3.
find . -name pom.xml -exec sed -i 's/4\.9\.4-SNAPSHOT/4.9.3/g' {} +

# The Java 25 compiler still supports the Java 8 APIs for these releases.
%pom_xpath_set pom:properties/pom:maven.compiler.source 8
%pom_xpath_set pom:properties/pom:maven.compiler.target 8
# This release tracks the XPath lexer implementation in its Java sources.
%pom_remove_plugin org.antlr:antlr4-maven-plugin runtime/Java

%pom_remove_plugin :maven-source-plugin runtime/Java
%pom_remove_plugin :maven-javadoc-plugin runtime/Java
%pom_remove_plugin us.bryon:graphviz-maven-plugin runtime/Java

# The published release also declares this automatic Java module name.
%pom_xpath_inject 'pom:instructions[pom:Bundle-SymbolicName]' \
    '<Automatic-Module-Name>org.antlr.antlr4.runtime</Automatic-Module-Name>' runtime/Java

%mvn_compat_version org.antlr:antlr4-master %{version}
%mvn_compat_version org.antlr:antlr4-runtime %{version}

%check
runtime=runtime/Java/target/antlr4-runtime-%{version}.jar
java --class-path "$runtime" %{SOURCE1} %{version}
unzip -p "$runtime" META-INF/MANIFEST.MF > runtime/Java/target/check-manifest
grep -F 'Bundle-SymbolicName: org.antlr.antlr4-runtime' runtime/Java/target/check-manifest
grep -F 'Export-Package: org.antlr.v4.runtime' runtime/Java/target/check-manifest
grep -F 'Automatic-Module-Name: org.antlr.antlr4.runtime' runtime/Java/target/check-manifest

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
