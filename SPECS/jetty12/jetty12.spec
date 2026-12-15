# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global modifier_version 1.0.13

Name:           jetty12
Version:        12.0.32
Release:        %autorelease
Summary:        Jetty 12 core server and EE8 servlet libraries
License:        EPL-2.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:a6858ee7e8d11d0a3a09aa0b41cc5ed50fec0f468bf39fab88c559caa258eaae
Source0:        https://codeload.github.com/jetty/jetty.project/tar.gz/refs/tags/jetty-%{version}#/jetty.project-jetty-%{version}.tar.gz
#!RemoteAsset:  sha256:8ecb27e70a3ee94ed1adfb8cc5a7a7481c3d3c75d43d4a041f41f208ad20f71f
Source1:        https://codeload.github.com/jetty-project/jetty-modify-sources-maven-plugin/tar.gz/refs/tags/jetty-modify-sources-maven-plugin-%{modifier_version}#/jetty-modify-sources-maven-plugin-%{modifier_version}.tar.gz
Source2:        reactor-pom.xml
# Use the debug API common to SLF4J 1.7 and 2.x.
Patch0:         2000-use-common-slf4j-api.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pci

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

# Generate Jetty 12 EE8 with the upstream Maven plugin and the Servlet 4 API.
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)

%description
Jetty 12 provides an embeddable HTTP server and session management.
The EE8 modules support applications that use the javax.servlet API.

%prep
%setup -q -c -a 1
mv jetty.project-jetty-%{version} current
mv jetty-modify-sources-maven-plugin-jetty-modify-sources-maven-plugin-%{modifier_version} modifier
cp %{SOURCE2} pom.xml
%patch -P 0 -p1

# Jetty generates the EE8 javax.servlet sources from its EE9 modules.
# Build its own source transformer first. The Hamcrest matchers are only
# referenced from the integration tests.
%pom_remove_dep org.hamcrest:hamcrest modifier
%pom_remove_plugin :maven-invoker-plugin modifier
# JavaParser 3.28 has a separate visitor for traditional Javadoc comments.
sed -i 's/JavadocComment/TraditionalJavadocComment/g' modifier/src/main/java/org/eclipse/jetty/toolchain/modifysources/ModifyEE9ToEE8.java

# Register the upstream ee9-to-ee8 Maven resource filter.
%pom_add_plugin org.eclipse.sisu:sisu-maven-plugin modifier '
  <executions>
    <execution><goals><goal>main-index</goal></goals></execution>
  </executions>'

pushd current
core=(jetty-{ee,http,io,jmx,security,server,session,util,util-ajax,xml})
ee8=(jetty-ee8-{nested,security,servlet,webapp})
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='jetty-core' and .!='jetty-ee8']"
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${core[*]} ',concat(' ',.,' ')))]" jetty-core
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ee8[*]} ',concat(' ',.,' ')))]" jetty-ee8
%pom_xpath_remove pom:build/pom:extensions
# The selected core and EE8 libraries have no dependencies on these BOMs.
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :duplicate-finder-maven-plugin
%pom_remove_plugin :jetty-version-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin jetty-core/jetty-util
# Configuration ZIPs are only used by the standalone Jetty distribution.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-shade-plugin jetty-core/jetty-http
# Maven still resolves the Surefire extension class path when tests are skipped.
%pom_remove_plugin -r :maven-surefire-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" jetty-core/jetty-session
# Use the commit recorded in the release archive and its modification time.
timestamp=$(stat -c %%Y VERSION.txt)000
%pom_xpath_inject pom:project/pom:properties "<buildNumber>f13f7f3ceda880938728d2378d201a661f2a9204</buildNumber><timestamp>$timestamp</timestamp>"
%pom_remove_plugin :maven-remote-resources-plugin
for dir in "${core[@]/#/jetty-core/}" "${ee8[@]/#/jetty-ee8/}"; do
    mkdir -p "$dir/src/main/resources/META-INF"
    cp -p LICENSE NOTICE.txt "$dir/src/main/resources/META-INF/"
done
%pom_xpath_set pom:ee9.module.path '${maven.multiModuleProjectDirectory}/current/jetty-ee9/${ee9.module}' jetty-ee8
%pom_change_dep org.eclipse.jetty.toolchain:jetty-servlet-api javax.servlet:javax.servlet-api:any jetty-ee8 jetty-ee8/jetty-ee8-nested
sed -i 's/requires transitive jetty.servlet.api;/requires transitive javax.servlet.api;/' \
    jetty-ee9/jetty-ee9-nested/src/main/java/module-info.java
popd

# Jetty 9 provides the default coordinates for the shared artifacts.
%mvn_package :jetty-reactor __noinstall
%mvn_package :jetty-modify-sources-maven-plugin __noinstall
for module in project http io jmx security server util util-ajax xml; do
    %mvn_compat_version "org.eclipse.jetty:jetty-$module" 12 %{version}
done

%files -f .mfiles
%doc current/README.md current/VERSION.txt
%license current/LICENSE current/NOTICE.txt

%changelog
%autochangelog
