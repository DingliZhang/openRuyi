# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-maven-plugin
Version:        4.9.5
Release:        %autorelease
Summary:        Maven plugin for compiling Scala sources
License:        Unlicense
URL:            https://github.com/davidB/scala-maven-plugin
VCS:            git:https://github.com/davidB/scala-maven-plugin.git
#!RemoteAsset:  sha256:96a98f266d4945b232ff366d3aad4be90ede4d2d56346b1f53a395b265a68693
Source0:        https://maven.aliyun.com/repository/central/net/alchim31/maven/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:b5065838cbac452dfc855ba6e6e031481ad2c68406f70d21ead9321374653e6c
Source1:        https://raw.githubusercontent.com/davidB/scala-maven-plugin/%{version}/UNLICENSE
Patch0:         0001-Compile-without-zinc.patch
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)

%description
The scala-maven-plugin compiles Scala sources in Maven projects. This package
is a bootstrap-oriented build which retains direct Scala compilation and omits
the upstream sbt zinc incremental-compiler integration.

%prep
%autosetup -c -T
install -d src/main/java
(cd src/main/java && unzip -q %{SOURCE0})
cp -p src/main/java/META-INF/maven/net.alchim31.maven/scala-maven-plugin/pom.xml pom.xml
cp -p %{SOURCE1} UNLICENSE
rm -rf src/main/java/META-INF src/main/java/sbt_inc
rm -f \
    src/main/java/scala_maven/ScalaCompilerLoader.java \
    src/main/java/scala_maven/ScalaContinuousCompileMojo.java \
    src/main/java/scala_maven/ScalaContinuousTestMojo.java \
    src/main/java/scala_maven/ScalaConsoleMojo.java \
    src/main/java/scala_maven/ScalaDocJarMojo.java \
    src/main/java/scala_maven/ScalaDocMojo.java \
    src/main/java/scala_maven/ScalaHelpMojo.java \
    src/main/java/scala_maven/ScalaRunMojo.java \
    src/main/java/scala_maven/ScalaScriptMojo.java
%patch -P 0 -p1

%pom_remove_dep org.scala-sbt:zinc_2.13
%pom_remove_dep org.apache.maven.reporting:maven-reporting-api
%pom_remove_dep org.apache.maven:maven-archiver
%pom_remove_dep org.apache.maven.doxia:doxia-sink-api
%pom_remove_dep org.apache.maven.shared:maven-invoker
%pom_remove_dep org.apache.maven.scm:maven-scm-api
%pom_remove_dep org.apache.maven.scm:maven-scm-provider-gitexe
%pom_remove_dep org.codehaus.plexus:plexus-archiver
%pom_remove_dep junit:junit
%pom_remove_dep uk.org.webcompere:system-stubs-junit4
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin
sed -i \
    -e 's|<maven.version.max>3.9</maven.version.max>|<maven.version.max>3.10</maven.version.max>|' \
    -e 's|<version>3.15.1</version>|<version>3.9.0</version>|g' \
    -e 's|<version>3.3.0</version>|<version>3.2.1</version>|' \
    -e 's|<version>3.14.0</version>|<version>3.12.1</version>|' \
    -e 's|<version>3.5.2</version>|<version>3.2.2</version>|' \
    -e 's|<version>3.4.2</version>|<version>3.3.0</version>|' \
    pom.xml

%build
%mvn_build -j -f -- -Dmaven.test.skip=true

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml | grep -F '<goal>compile</goal>'
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml | grep -F '<goal>testCompile</goal>'

%files -f .mfiles
%license UNLICENSE

%changelog
%autochangelog
