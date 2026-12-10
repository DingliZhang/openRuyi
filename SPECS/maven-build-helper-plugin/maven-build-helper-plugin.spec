# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-build-helper-plugin
Version:        3.0.0
Release:        %autorelease
Summary:        Maven plugin for additional source roots and build properties
License:        MIT
URL:            https://www.mojohaus.org/build-helper-maven-plugin/
VCS:            git:https://github.com/mojohaus/build-helper-maven-plugin.git
#!RemoteAsset:  sha256:4264c0c3df552136ad5b4f3af206a259a28c85eac1fe995272f1235044636da6
Source0:        https://maven.aliyun.com/repository/central/org/codehaus/mojo/build-helper-maven-plugin/%{version}/build-helper-maven-plugin-%{version}-sources.jar
#!RemoteAsset:  sha256:11bdb5257c8a5192d8af20ac641af908c64a5f7694081df703be6adfbd694eb1
Source1:        https://maven.aliyun.com/repository/central/org/codehaus/mojo/build-helper-maven-plugin/%{version}/build-helper-maven-plugin-%{version}.pom
#!RemoteAsset:  sha256:d76ac8f8e8f0b2f3e060449106116db35c458af36fe4e59076ba31de022737ad
Source2:        https://raw.githubusercontent.com/mojohaus/build-helper-maven-plugin/build-helper-maven-plugin-%{version}/LICENSE.txt
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.beanshell:bsh)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
The Build Helper Maven plugin adds source and resource roots and evaluates
small BeanShell property scripts during a Maven build. This reduced offline
package provides the add-source, add-test-source, add-resource,
add-test-resource, regex property, and bsh-property goals used by HBase.

%prep
%autosetup -c -T
install -d src/main/java
(cd src/main/java && unzip -q %{SOURCE0})
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} LICENSE.txt

# Only keep the goals needed by the offline HBase build. In particular this
# removes the file-management dependent up-to-date property goals.
find src/main/java/org/codehaus/mojo/buildhelper -type f -name '*.java' \
    ! -name 'AbstractAddResourceMojo.java' \
    ! -name 'AbstractDefinePropertyMojo.java' \
    ! -name 'AddResourceMojo.java' \
    ! -name 'AddSourceMojo.java' \
    ! -name 'AddTestResourceMojo.java' \
    ! -name 'AddTestSourceMojo.java' \
    ! -name 'BeanshellPropertyMojo.java' \
    ! -name 'AbstractRegexPropertyMojo.java' \
    ! -name 'RegexPropertiesMojo.java' \
    ! -name 'RegexPropertyMojo.java' \
    ! -name 'RegexPropertySetting.java' \
    -delete

%pom_remove_parent
%pom_remove_plugin org.apache.maven.plugins:maven-invoker-plugin
sed -i '0,/  <artifactId>build-helper-maven-plugin<\/artifactId>/s//  <groupId>org.codehaus.mojo<\/groupId>\n  <artifactId>build-helper-maven-plugin<\/artifactId>/' pom.xml
%pom_xpath_set pom:properties/pom:mavenVersion 3.9.11
%pom_remove_dep org.testng:testng
%pom_remove_dep org.apache.maven.shared:file-management
%pom_remove_dep org.assertj:assertj-core
sed -i \
    -e 's|<version>2.0b4</version>|<version>2.1.0</version>|' \
    -e 's|<version>3.5</version>|<version>3.9.0</version>|g' \
    pom.xml

%build
%mvn_build -j -f -- -Dmaven.test.skip=true -Dmaven.compiler.release=8

%install
%mvn_install

%check
jar tf target/build-helper-maven-plugin-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents
for goal in add-source add-test-source add-resource add-test-resource bsh-property regex-property regex-properties; do
    unzip -p target/build-helper-maven-plugin-%{version}.jar META-INF/maven/plugin.xml | grep -F "<goal>$goal</goal>"
done

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
