# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Gitlink at test-resources in the upstream release tag.
%global resources_commit 67a7aa5ac345fa46bfcb5fc1154ed14807e3f87d

Name:           xmlunit
Version:        2.14.1
Release:        %autorelease
Summary:        Java XML comparison and validation libraries
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://www.xmlunit.org/
VCS:            git:https://github.com/xmlunit/xmlunit.git
#!RemoteAsset:  sha256:b446fef0c7e8b6649111df3691e90b34f277d9e9aa0b5da1d142f82f772bf3d4
Source0:        https://github.com/xmlunit/xmlunit/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:635c82fb1538b4db4ef9b236317ea732ac6c166c3d64080c987883a50b123102
Source1:        https://codeload.github.com/xmlunit/test-resources/tar.gz/%{resources_commit}#/test-resources-%{resources_commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# The Jakarta JAXB adapter needs JAXB 3 or later. Core uses javax.xml.bind.
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  '!xmlunit-jakarta-jaxb-impl'

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
XMLUnit provides XML comparison, XPath assertions, and markup validation
for Java tests. It includes the original XMLUnit API used by older test
suites and the Hamcrest matchers.

%package assertj
Summary:        XMLUnit assertions for AssertJ
License:        Apache-2.0

%description assertj
The original and AssertJ 3 adapters provide fluent XML assertions.

%prep
%autosetup -a 1
mv -T test-resources-%{resources_commit} test-resources

# Resolve the upstream book schema from the adjacent test data offline.
sed -Ei 's@https://[^" ]+/Book[.]xsd@Book.xsd@g' \
    test-resources/{BookXsdGenerated,BookXsdGeneratedWithComment,invalidBook}.xml

# The source release has no Git metadata. Omit release report generation.
%pom_remove_plugin org.codehaus.mojo:buildnumber-maven-plugin
%pom_remove_plugin -r org.cyclonedx:cyclonedx-maven-plugin
%pom_xpath_remove -rf pom:X-Git-Hash

# Assembly creates a second copy of the source release. Shade only adds
# the sumo classifier with a bundled copy of xmlunit-core.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-shade-plugin xmlunit-legacy

# JAXP needs an absolute base URI for DTDs and schemas in stream inputs.
%pom_xpath_set pom:user.dir '${project.basedir}' xmlunit-legacy

# Hamcrest no longer ships the annotation for its old code generator.
sed -i -e '/^import org[.]hamcrest[.]Factory;$/d' -e '/^[[:space:]]*@Factory[[:space:]]*$/d' \
    xmlunit-matchers/src/main/java/org/xmlunit/matchers/*.java

# AssertJ 3 added a protected method with the same signature. Keep the
# private stack filter of the original adapter independent of that API.
sed -i "s/isElementOfCustomAssert/isXmlUnitStackFrame/g" \
    xmlunit-assertj/src/main/java/org/xmlunit/assertj/CustomAbstractAssert.java

%mvn_compat_version org.xmlunit:xmlunit-bom "" %{version}

%mvn_package :xmlunit-assertj assertj
%mvn_package :xmlunit-assertj3 assertj

%files -f .mfiles
%doc README.md
%license LICENSE xmlunit-legacy/LICENSE.txt

%files assertj -f .mfiles-assertj
%license LICENSE

%changelog
%autochangelog
