# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag JAVAMAIL-1_6_2

Name:           javamail
Version:        1.6.2
Release:        %autorelease
Summary:        JavaMail API and reference implementation
License:        CDDL-1.1 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://javaee.github.io/javamail/
VCS:            git:https://github.com/javaee/javamail.git
#!RemoteAsset:  sha256:870e17293628437a03ae03404f51105c1ab8f682594cb18e005cb99e15d01d24
Source0:        https://codeload.github.com/javaee/javamail/tar.gz/refs/tags/%{tag}#/javamail-%{tag}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Follow the JDK logging handler's null-record behavior.
Patch1:         2001-handle-null-log-records.patch
# https://github.com/jakartaee/mail-api/commit/1580d063cdcd966cfebcb2f1e3a29094bb0ad22d
Patch2:         1000-accept-dots-in-quoted-local-part.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:javax.activation)
BuildRequires:  mvn(net.java:jvnet-parent:pom:1)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.glassfish.hk2:osgiversion-maven-plugin)

%description
JavaMail provides the javax.mail API, Internet message handling, SMTP,
IMAP and POP3 providers, Gmail extensions, delivery status notifications
and a logging handler.

%prep
%autosetup -p1 -n javamail-%{tag}
%pom_disable_module android
# Keep the distribution parent, excluding the web application demos.
%pom_xpath_replace "pom:profile[pom:id='build-only']/pom:modules" '<modules><module>parent-distrib</module></modules>'
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_change_dep javax.activation:activation com.sun.activation:javax.activation:any mail
# JavaMail 1.6 targets Java 7 and treats warnings from later JDKs as errors.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']//pom:source[text()='1.7']" 8 . mail
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']//pom:target[text()='1.7']" 8 . mail
%pom_xpath_remove "pom:compilerArgs/pom:arg[text()='-Werror']" mail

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
    <includes><include>javax/**</include><include>META-INF/LICENSE.txt</include></includes>
  </resource></resources>' mailapijar
%pom_xpath_inject pom:project/pom:build '
  <resources>
    <resource><directory>src/main/resources</directory></resource>
    <resource>
      <directory>${project.basedir}/../mail/target/classes</directory>
      <includes>
        <include>META-INF/LICENSE.txt</include>
        <include>${mail.classes}</include>
        <include>${mail.extraClasses}</include>
      </includes>
    </resource>
  </resources>' parent-distrib

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
