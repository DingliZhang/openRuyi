# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global modifier_version 1.0.15

Name:           jetty
Version:        12.1.16
Release:        %autorelease
Summary:        Jetty 12 HTTP, WebSocket and EE8 and EE11 servlet libraries
License:        EPL-2.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:bb65b9166e5bacbd7f2804ce8aa3f9b4c2493460c8762ece57a0eda2143bf2df
Source0:        https://codeload.github.com/jetty/jetty.project/tar.gz/refs/tags/jetty-%{version}#/jetty.project-jetty-%{version}.tar.gz
#!RemoteAsset:  sha256:1bae6777a607a4a84cde69c878fec1a2b31f9bd18dba12371a7e7574b3aa5281
Source1:        https://codeload.github.com/jetty-project/jetty-modify-sources-maven-plugin/tar.gz/refs/tags/jetty-modify-sources-maven-plugin-%{modifier_version}#/jetty-modify-sources-maven-plugin-%{modifier_version}.tar.gz
Source2:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pci

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.lang-model)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) >= 6.0
BuildRequires:  mvn(org.apache.tomcat:tomcat-servlet-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-bom:pom:)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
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
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)

%description
Jetty 12 provides embeddable HTTP and WebSocket servers and clients.
The EE8 modules support the javax.servlet API and the EE11 modules
provide integration with Jakarta Servlet 6.1.

%prep
%setup -q -c -a 1
mv jetty.project-jetty-%{version} current
mv jetty-modify-sources-maven-plugin-jetty-modify-sources-maven-plugin-%{modifier_version} modifier
cp %{SOURCE2} pom.xml
ln -s current/build build

# Jetty generates the EE8 javax.servlet sources from its EE9 modules.
# Build its own source transformer first. The Hamcrest matchers are only
# referenced from the integration tests.
%pom_xpath_remove /pom:project/pom:parent modifier
%pom_xpath_inject pom:properties '<maven.compiler.release>17</maven.compiler.release>' modifier
%pom_remove_dep org.hamcrest:hamcrest modifier
%pom_remove_plugin :maven-invoker-plugin modifier
# Use the JavaParser 3.28 Javadoc visitor and the Maven Filtering 3.3
# copyFile signature. Neither transformer reads the overwrite argument.
filters=modifier/src/main/java/org/eclipse/jetty/toolchain/modifysources
sed -i 's/JavadocComment/TraditionalJavadocComment/g' "$filters/ModifyEE9ToEE8.java"
sed -i -e '/^import org\.apache\.maven\.shared\.filtering\.ChangeDetection;/d' \
    -e 's/ChangeDetection changeDetection/boolean overwrite/g' \
    "$filters"/{ModFilesFiltering,ResourcesFiltering}.java

pushd current
core=(jetty-{alpn,annotations,bom,client,compression,ee,http,io,jmx,jndi,plus,security,server,session,util,util-ajax,websocket,xml})
ee8=(jetty-ee8-{nested,security,servlet,webapp})
ee10=(jetty-ee10-{annotations,bom,plus,proxy,servlet,servlets,webapp})
ee11=(jetty-ee11-{annotations,plus,servlet,webapp,websocket})
ws=(jetty-websocket-core-{client,common,server} jetty-websocket-jetty-{api,client,common,server})
ee11ws=(jetty-ee11-websocket-{jetty-server,servlet})
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='jetty-core' and .!='jetty-ee8' and .!='jetty-ee10' and .!='jetty-ee11']"
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${core[*]} ',concat(' ',.,' ')))]" jetty-core
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ee8[*]} ',concat(' ',.,' ')))]" jetty-ee8
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ee10[*]} ',concat(' ',.,' ')))]" jetty-ee10
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ee11[*]} ',concat(' ',.,' ')))]" jetty-ee11
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ws[*]} ',concat(' ',.,' ')))]" jetty-core/jetty-websocket
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${ee11ws[*]} ',concat(' ',.,' ')))]" jetty-ee11/jetty-ee11-websocket
%pom_xpath_remove "pom:modules/pom:module[.!='jetty-alpn-client']" jetty-core/jetty-alpn
%pom_xpath_remove "pom:modules/pom:module[.!='jetty-compression-common' and .!='jetty-compression-gzip' and .!='jetty-compression-server']" jetty-core/jetty-compression
%pom_disable_module jetty-ee-test-resources jetty-core/jetty-ee
%pom_xpath_remove pom:build/pom:extensions

# Retain the ASM BOM for annotation scanning. Other BOMs select optional
# integrations and test fixtures outside these server and client modules.
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import' and pom:artifactId!='asm-bom']"
%pom_remove_dep org.apache.directory.api:api-parent jetty-core/jetty-security
%pom_xpath_set pom:properties/pom:slf4j.version 2

# Resolve the EE APIs directly. The default Servlet API package is still
# for Servlet 5, while Tomcat 11 exports the Jakarta Servlet 6.1 module.
%pom_remove_dep jakarta.platform:jakarta.jakartaee-bom jetty-ee8 jetty-ee10 jetty-ee11
# EE10 implements Servlet 6.0. EE11 needs the new 6.1 methods from Tomcat 11.
%pom_change_dep -r jakarta.servlet:jakarta.servlet-api org.apache.tomcat:tomcat-servlet-api:any jetty-ee11
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 jetty-ee10/jetty-ee10-annotations jetty-ee11/jetty-ee11-annotations
%pom_change_dep jakarta.transaction:jakarta.transaction-api ::2 jetty-ee10/jetty-ee10-plus jetty-ee11/jetty-ee11-plus
%pom_change_dep jakarta.el:jakarta.el-api ::any jetty-ee11/jetty-ee11-plus
for dep in jakarta.enterprise:jakarta.enterprise.cdi-api \
           jakarta.enterprise:jakarta.enterprise.lang-model jakarta.inject:jakarta.inject-api \
           jakarta.interceptor:jakarta.interceptor-api; do
    %pom_change_dep "$dep" ::any jetty-ee10/jetty-ee10-plus jetty-ee11/jetty-ee11-plus
done

%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :duplicate-finder-maven-plugin
%pom_remove_plugin :jetty-version-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin . jetty-core/jetty-util
# Configuration ZIPs are only used by the standalone Jetty distribution.
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='config' or pom:id='config-template']"
%pom_remove_plugin :maven-shade-plugin jetty-core/jetty-http jetty-core/jetty-client
%pom_remove_plugin :maven-dependency-plugin jetty-core/jetty-client
# Maven still resolves the Surefire extension class path when tests are skipped.
%pom_remove_plugin -r :maven-surefire-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" jetty-core/jetty-session
# Use the commit recorded in the release archive and its modification time.
timestamp=$(stat -c %%Y VERSION.txt)000
%pom_xpath_inject pom:project/pom:properties "<buildNumber>dce2fbc10abcc2da9f2bbbe3cebbc319102b21a8</buildNumber><timestamp>$timestamp</timestamp>"
%pom_remove_plugin :maven-remote-resources-plugin
for dir in "${core[@]/#/jetty-core/}" "${ee8[@]/#/jetty-ee8/}" "${ee10[@]/#/jetty-ee10/}" "${ee11[@]/#/jetty-ee11/}" \
           "${ws[@]/#/jetty-core/jetty-websocket/}" "${ee11ws[@]/#/jetty-ee11/jetty-ee11-websocket/}" \
           jetty-core/jetty-alpn/jetty-alpn-client jetty-core/jetty-ee/jetty-ee-webapp \
           jetty-core/jetty-compression/jetty-compression-{common,gzip,server}; do
    mkdir -p "$dir/src/main/resources/META-INF"
    cp -p LICENSE NOTICE.txt "$dir/src/main/resources/META-INF/"
done
%pom_xpath_set pom:ee9.module.path '${maven.multiModuleProjectDirectory}/current/jetty-ee9/${ee9.module}' jetty-ee8
# The webapp child overrides the resource paths inherited from EE8.
# Use the same reactor-relative EE9 source tree for its service providers.
sed -i 's|${maven.multiModuleProjectDirectory}/jetty-ee9/jetty-ee9-webapp/|${ee9.module.path}/|g' \
    jetty-ee8/jetty-ee8-webapp/pom.xml
%pom_change_dep org.eclipse.jetty.toolchain:jetty-servlet-api javax.servlet:javax.servlet-api:any jetty-ee8 jetty-ee8/jetty-ee8-nested
sed -i 's/requires transitive jetty.servlet.api;/requires transitive javax.servlet.api;/' \
    jetty-ee9/jetty-ee9-nested/src/main/java/module-info.java
popd

# Jetty 9 provides the default coordinates for the shared artifacts.
%mvn_package :jetty-reactor __noinstall
%mvn_package :jetty-modify-sources-maven-plugin __noinstall
for module in alpn-client annotations client http io jmx jndi plus project security server util util-ajax xml; do
    %mvn_compat_version "org.eclipse.jetty:jetty-$module" 12 %{version}
done

%build -a
# The embedded server discovers the WEB-INF and web.xml handlers via ServiceLoader.
unzip -p current/jetty-ee8/jetty-ee8-webapp/target/jetty-ee8-webapp-%{version}.jar \
    META-INF/services/org.eclipse.jetty.ee8.webapp.Configuration | \
    grep -Fx 'org.eclipse.jetty.ee8.webapp.WebXmlConfiguration'

%files -f .mfiles
%doc current/README.md current/VERSION.txt
%license current/LICENSE current/NOTICE.txt

%changelog
%autochangelog
