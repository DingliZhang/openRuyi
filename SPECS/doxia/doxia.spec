# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The release has trailing whitespace in several XML patch contexts.
%global _default_patch_flags %{_default_patch_flags} -l

Name:           doxia
Version:        1.11.1
Release:        %autorelease
Summary:        Apache Doxia document processing components
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/
VCS:            git:https://github.com/apache/maven-doxia.git
#!RemoteAsset:  sha256:642f5646ff2cb9d7a9ca1f20897e6db96e6fc7985b0dfa7731e10b7126503c36
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-%{version}-source-release.zip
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

# Both Modello and the Plexus metadata plugin need the Doxia sink API to build.
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  unzip

%description
Apache Doxia uses a common document model for reading and writing markup.
This package contains the logging and sink APIs and shared test documents.

%package core
Summary:        Doxia document processing engine and site formats

%description core
Apache Doxia processes markup using a common document model. The engine
and site formats support APT, Confluence, DocBook, FAQ, XDoc, XHTML, and
HTML5 output and input for Maven documentation and reports.

%package core-tests
Summary:        Doxia test classes and fixtures for site formats
Requires:       %{name}-core = %{version}-%{release}

%description core-tests
The reusable test library supplies parser and sink fixtures for testing
Doxia format modules and the site renderer.

%prep
%autosetup -N -n doxia-%{version}
find . -name pom.xml -exec sed -i 's/\r$//' {} +
sed -i 's/\r$//' doxia-core/src/test/java/org/apache/maven/doxia/sink/impl/AbstractSinkTest.java
%autopatch -p1

install -d target/xhtml-dtd
install -pm 0644 %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} target/xhtml-dtd/

%mvn_package :doxia-core:jar:tests: core-tests
%mvn_package :doxia-core core
%mvn_file :doxia-core doxia-core/doxia-core
%mvn_package :doxia-module* core
%mvn_file :{doxia-module*} doxia-core/@1

for module in doxia-logging-api doxia-sink-api doxia-test-docs doxia-core doxia-modules/doxia-module-*; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

sed -i 's/\r$//' README.md

%build
# Generate the Modello sources before compiling with the distribution plugins.
%{?jpb_env} xmvn -B -o -pl :doxia-core,:doxia-module-fml -am \
    -DjavaVersion=8 -Dmaven.consumer.pom=false generate-sources
for module in doxia-core doxia-modules/doxia-module-fml; do
    %pom_remove_plugin :modello-maven-plugin "$module"
    mkdir -p "$module/src/main/java"
    cp -pr "$module/target/generated-sources/modello/." "$module/src/main/java/"
done
%pom_remove_plugin :plexus-component-metadata

modules=:doxia-core,:doxia-module-apt,:doxia-module-confluence,:doxia-module-docbook-simple,:doxia-module-fml,:doxia-module-xdoc,:doxia-module-xhtml,:doxia-module-xhtml5
xmvn -B -o -pl "$modules" -am -DjavaVersion=8 -Dmaven.compiler.release=8 compile
# The Plexus goal needs the reactor compile class path. Reuse the classes
# built above so that the bootstrap compiler never compiles Doxia.
%{?jpb_env} xmvn -B -o -pl "$modules" -am -DjavaVersion=8 -Dmaven.main.skip=true compile \
    org.codehaus.plexus:plexus-component-metadata:generate-metadata
%undefine jpb_env
%mvn_build -j -- -pl "$modules" -am -DjavaVersion=8 -Dmaven.compiler.release=8 -Dmaven.consumer.pom=false

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files core -f .mfiles-core
%doc README.md
%license LICENSE NOTICE

%files core-tests -f .mfiles-core-tests
%license LICENSE NOTICE

%changelog
%autochangelog
