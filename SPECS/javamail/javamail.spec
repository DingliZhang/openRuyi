# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javamail
Version:        1.6.8
Release:        %autorelease
Summary:        JavaMail API and reference implementation
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/jakartaee/mail-api
VCS:            git:https://github.com/jakartaee/mail-api.git
#!RemoteAsset:  sha256:b2c7f7247dfb9afc4ebcbded63ae492993781441ec4f96e54acdda5d799ee494
Source0:        https://codeload.github.com/jakartaee/mail-api/tar.gz/refs/tags/%{version}#/mail-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
# Keep the library and provider reactor. The upstream build-only profile adds web demos and publication modules.
BuildOption(build):  --
BuildOption(build):  -P!build-only

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.glassfish.hk2:osgiversion-maven-plugin)

%description
JavaMail provides the javax.mail API, Internet message handling, SMTP,
IMAP and POP3 providers, Gmail extensions, delivery status notifications
and a logging handler.


%prep
%autosetup -n mail-api-%{version}
%pom_disable_module android
# JDK 25 no longer emits Java 7 class files. Keep the separate JPMS pass.
%pom_xpath_set "pom:execution[pom:id='base-compile-7']/pom:configuration/pom:release" 8
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :directory-maven-plugin
%pom_xpath_inject pom:project/pom:properties '<main.basedir>${maven.multiModuleProjectDirectory}</main.basedir>'
# Upstream renamed the API before switching namespaces. Keep the 1.x
# artifacts distinct from the Jakarta Mail 2 API on the same system.
%pom_xpath_set pom:project/pom:groupId javax.mail mailapijar
%pom_xpath_set pom:project/pom:artifactId javax.mail-api mailapijar
%mvn_alias com.sun.mail:jakarta.mail com.sun.mail:javax.mail
%mvn_file com.sun.mail:jakarta.mail %{name}/jakarta.mail %{name}/javax.mail

# Use the classes built by the first module in the reactor. Keep the
# upstream class selections for the two API jars and protocol providers.
%pom_remove_plugin :maven-dependency-plugin mailapi mailapijar parent-distrib
%pom_xpath_inject pom:project/pom:build '
  <resources><resource>
    <directory>${project.basedir}/../mail/target/classes</directory>
    <includes>
      <include>javax/**</include>
      <include>com/sun/mail/util/**</include>
      <include>com/sun/mail/auth/**</include>
      <include>com/sun/mail/handlers/**</include>
      <include>META-INF/*</include>
    </includes>
    <excludes>
      <exclude>javax/mail/package.html</exclude>
      <exclude>com/sun/mail/util/logging/**</exclude>
      <exclude>META-INF/javamail.default.*</exclude>
    </excludes>
  </resource></resources>' mailapi
%pom_xpath_inject pom:project/pom:build '
  <resources><resource>
    <directory>${project.basedir}/../mail/target/classes</directory>
    <includes><include>javax/**</include><include>META-INF/LICENSE.md</include></includes>
  </resource></resources>' mailapijar
%pom_xpath_inject pom:project/pom:build '
  <resources>
    <resource><directory>src/main/resources</directory></resource>
    <resource>
      <directory>${project.basedir}/../mail/target/classes</directory>
      <includes>
        <include>META-INF/LICENSE.md</include>
        <include>${mail.classes}</include>
        <include>${mail.extraClasses}</include>
      </includes>
    </resource>
  </resources>' parent-distrib

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
