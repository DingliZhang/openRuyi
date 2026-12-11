# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The release has trailing whitespace in several XML patch contexts.
%global _default_patch_flags %{_default_patch_flags} -l

Name:           doxia-core
Version:        1.11.1
Release:        %autorelease
Summary:        Doxia document processing engine and site formats
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/
VCS:            git:https://github.com/apache/maven-doxia.git
#!RemoteAsset:  sha256:642f5646ff2cb9d7a9ca1f20897e6db96e6fc7985b0dfa7731e10b7126503c36
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-%{version}-source-release.zip
# Generated Java sources for the upstream document and FAQ models.
#!RemoteAsset:  sha256:06638861b211b307710abc5153edfe18b3173a190449b4a9b1a4d53a38bbeee8
Source1:        https://maven.aliyun.com/repository/central/org/apache/maven/doxia/doxia-core/%{version}/doxia-core-%{version}-sources.jar
#!RemoteAsset:  sha256:ad99a6d6ce0fece4a0ec1d09a84a1de6952dcd70a40d15a58b1142c7a18540b5
Source2:        https://maven.aliyun.com/repository/central/org/apache/maven/doxia/doxia-module-fml/%{version}/doxia-module-fml-%{version}-sources.jar
# XHTML validation fixtures cached by the tests.
#!RemoteAsset:  sha256:c477851fac23a922dcfdbde97d2f8c3cdc6dbf3e5abc298b31b6601369e71d40
Source3:        https://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd
#!RemoteAsset:  sha256:3da1daad08f93b8aff7a32d5447f94853d517561d9c7d0c7bc3ee5c002d12a38
Source4:        https://www.w3.org/TR/xhtml1/DTD/xhtml-lat1.ent
#!RemoteAsset:  sha256:a6cd0f9c59e488b8c8e2de80c31c6811f316a3919cd9a0725b5390a8fc785d61
Source5:        https://www.w3.org/TR/xhtml1/DTD/xhtml-symbol.ent
#!RemoteAsset:  sha256:7f9518026c59ccee47a02ed74e43f8946d92207d438a7f540a0f3c28f05fa27e
Source6:        https://www.w3.org/TR/xhtml1/DTD/xhtml-special.ent
# Adapt the selected engine and site format modules to the system Maven tools.
Patch2000:      2000-build-site-formats-offline.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -pl :doxia-core,:doxia-module-apt,:doxia-module-confluence,:doxia-module-docbook-simple,:doxia-module-fml,:doxia-module-xdoc,:doxia-module-xhtml,:doxia-module-xhtml5 -DjavaVersion=8 -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-logging-api) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-test-docs) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia:pom:) = %{version}
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  unzip

%description
Apache Doxia processes markup using a common document model. The engine
and site formats support APT, Confluence, DocBook, FAQ, XDoc, XHTML, and
HTML5 output and input for Maven documentation and reports.

%package tests
Summary:        Doxia test classes and fixtures for site formats
Requires:       %{name} = %{version}-%{release}

%description tests
The reusable test library supplies parser and sink fixtures for testing
Doxia format modules and the site renderer.

%prep
%autosetup -N -n doxia-%{version}
find . -name pom.xml -exec sed -i 's/\r$//' {} +
sed -i 's/\r$//' doxia-core/src/test/java/org/apache/maven/doxia/sink/impl/AbstractSinkTest.java
%autopatch -p1

unzip -q -n %{SOURCE1} 'org/apache/maven/doxia/document/*.java' -d doxia-core/src/main/java
unzip -q -n %{SOURCE2} 'org/apache/maven/doxia/module/fml/model/*.java' \
    -d doxia-modules/doxia-module-fml/src/main/java
install -d target/xhtml-dtd
install -pm 0644 %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} target/xhtml-dtd/

%mvn_package :doxia-core:jar:tests: tests

for module in doxia-core doxia-modules/doxia-module-*; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

%build -a
%mvn_artifact -Dtype=pom doxia-modules/pom.xml

%check
jar tf doxia-core/target/doxia-core-%{version}.jar > jar-contents
grep -Fx 'org/apache/maven/doxia/document/io/xpp3/DocumentXpp3Reader.class' jar-contents
grep -Fx 'META-INF/plexus/components.xml' jar-contents
for module in xhtml xhtml5; do
    archive="doxia-modules/doxia-module-$module/target/doxia-module-$module-%{version}.jar"
    jar tf "$archive" > jar-contents
    grep -Fx 'META-INF/plexus/components.xml' jar-contents
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files tests -f .mfiles-tests
%license LICENSE NOTICE

%changelog
%autochangelog
