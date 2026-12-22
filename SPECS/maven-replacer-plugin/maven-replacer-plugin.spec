# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-replacer-plugin
Version:        1.5.3
Release:        %autorelease
Summary:        Maven plugin for replacing text and XML content
License:        Apache-2.0
URL:            https://code.google.com/archive/p/maven-replacer-plugin/
# VCS: No VCS link available
#!RemoteAsset:  sha256:aa16e5f2f2f50f05b8d65ae88853984316d9a293d0151abe5c00b57a8cba1cad
Source0:        https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/maven-replacer-plugin/source-archive.zip#/maven-replacer-source-archive.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(xerces:xercesImpl)

%description
The Maven Replacer plugin applies regular expression or literal text
substitutions and XML transformations during a Maven build.

%prep
%autosetup -c -T
# The complete tagged SVN tree is part of the Google Code source archive.
unzip -q %{SOURCE0} 'maven-replacer-plugin/tags/replacer-%{version}/trunk/*' -x '*/.svn/*'
cp -a maven-replacer-plugin/tags/replacer-%{version}/trunk/. .
%pom_remove_parent
%pom_remove_plugin :dashboard-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-release-plugin
# The upstream artifact ID is simply "replacer".
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-plugin-plugin']" \
    '<configuration><goalPrefix>replacer</goalPrefix></configuration>'

%pom_change_dep org.mockito:mockito-all org.mockito:mockito-core:4.11.0:test
%pom_change_dep org.hamcrest:hamcrest-all org.hamcrest:hamcrest:3.0:test
find src/test/java -name '*.java' -exec sed -i \
    -e 's/verifyZeroInteractions/verifyNoInteractions/g' \
    -e 's/org.hamcrest.text.StringStartsWith.startsWith/org.hamcrest.Matchers.startsWith/' \
    -e 's/org.mockito.runners.MockitoJUnitRunner/org.mockito.junit.MockitoJUnitRunner/' \
    -e 's/org.mockito.Matchers.argThat/org.mockito.hamcrest.MockitoHamcrest.argThat/' \
    -e 's/org.mockito.Matchers\./org.mockito.ArgumentMatchers./g' {} +
# This fixture leaves the encoding unset. Mockito 4 excludes null from
# anyString(), and the processor consults the replacement token only.
tests=src/test/java/com/google/code/maven_replacer_plugin
sed -i 's/readFile(anyString(), anyString())/readFile(anyString(), org.mockito.ArgumentMatchers.isNull())/' \
    "$tests/ReplacerMojoTest.java"
# Set a base directory so that both absolute-path cases actually
# exercise the isAbsolutePath branch instead of short-circuiting.
sed -i '/when(fileUtils.isAbsolutePath(FILE))/i\        mojo.setBasedir(BASE_DIR);' "$tests/ReplacerMojoTest.java"
sed -i '/when(replacement.getValue()).thenReturn(VALUE);/d' "$tests/ReplacementProcessorTest.java"
sed -i 's|<source>1.5</source>|<source>8</source>|; s|<target>1.5</target>|<target>8</target>|' pom.xml

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
