# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetty-11
Version:        11.0.26
Release:        %autorelease
Summary:        Jetty 11 HTTP libraries for Jakarta Servlet 5
License:        EPL-2.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:a628b51a446773260d2bd5e4d1906bc900b7016197a09dd838cae3d0cef598c6
Source0:        https://codeload.github.com/jetty/jetty.project/tar.gz/refs/tags/jetty-%{version}#/jetty.project-jetty-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.mail:jakarta.mail-api)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Jetty provides an HTTP server and client, an embeddable servlet
container and proxy support. This compatibility package supplies the
Jetty 11 API used by applications targeting Jakarta Servlet 5.

%prep
%autosetup -n jetty.project-jetty-%{version}
modules=(jetty-{alpn,client,http,io,jmx,jndi,plus,proxy,security,server,servlet,servlets,util,util-ajax,webapp,xml})
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(contains(' ${modules[*]} ',concat(' ',.,' ')))]"
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='jetty-alpn-client']" jetty-alpn
%pom_xpath_remove "pom:profile[pom:id='jdk17' and pom:modules/pom:module='jetty-p2']"
%pom_xpath_remove pom:build/pom:extensions
# The selected libraries do not use the BOMs for optional integrations.
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import']"
%pom_xpath_remove -r "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :jetty-version-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin jetty-util
# Configuration archives belong to the standalone Jetty distribution.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-shade-plugin jetty-http jetty-client
%pom_remove_plugin :maven-dependency-plugin jetty-client
%pom_remove_plugin -r :maven-surefire-plugin
%pom_remove_plugin :maven-source-plugin jetty-alpn/jetty-alpn-client

# Use the tag's commit and timestamp in the Jetty version resource.
timestamp=$(stat -c %%Y VERSION.txt)000
%pom_xpath_inject pom:project/pom:properties "<buildNumber>7559873b6e46eea7c2c6da2b58327ea2ecf941f4</buildNumber><timestamp>$timestamp</timestamp>"
%pom_remove_plugin :maven-remote-resources-plugin
for module in "${modules[@]}" jetty-alpn/jetty-alpn-client; do
    mkdir -p "$module/src/main/resources/META-INF"
    cp -p LICENSE NOTICE.txt "$module/src/main/resources/META-INF/"
done

# The distribution's Servlet 5 JAR exposes the jakarta.servlet module.
# The parent already manages the standard Servlet API.
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='jetty-jakarta-servlet-api']"
%pom_change_dep -r org.eclipse.jetty.toolchain:jetty-jakarta-servlet-api jakarta.servlet:jakarta.servlet-api
sed -i 's/requires transitive jetty.servlet.api;/requires transitive jakarta.servlet;/' \
    jetty-{server,servlets}/src/main/java/module-info.java
%pom_change_dep jakarta.activation:jakarta.activation-api ::2 jetty-jndi
%pom_change_dep jakarta.transaction:jakarta.transaction-api ::2 jetty-plus
# The JTA module requires jakarta.cdi, which the API marks as provided.
%pom_add_dep jakarta.annotation:jakarta.annotation-api:3:provided jetty-plus
%pom_add_dep jakarta.enterprise:jakarta.enterprise.cdi-api:any:provided jetty-plus
%pom_xpath_set pom:properties/pom:slf4j.version 2
%mvn_compat_version org.eclipse.jetty: 11 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
