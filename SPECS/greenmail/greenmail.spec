# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           greenmail
Version:        1.6.15
Release:        %autorelease
Summary:        In-process mail servers for Java application tests
License:        Apache-2.0
URL:            https://greenmail-mail-test.github.io/greenmail/
#!RemoteAsset:  sha256:5c85ededd5a591722241fbf310beda365800f69b3c15c9ffe3ca11612298e688
Source0:        https://codeload.github.com/greenmail-mail-test/greenmail/tar.gz/refs/tags/release-%{version}#/%{name}-release-%{version}.tar.gz
Patch2000:      2000-generate-test-certificates-with-bcpkix.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.hamcrest:hamcrest-library)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)

%description
GreenMail provides SMTP, IMAP and POP3 test servers and a Java API to
inspect messages in local mailboxes.

%package junit4
Summary:        GreenMail integration for JUnit 4

%description junit4
This package provides GreenMail rules for JUnit 4.

%package junit5
Summary:        GreenMail integration for JUnit Jupiter

%description junit5
This package provides the GreenMail extension for JUnit Jupiter.

%prep
%autosetup -n %{name}-release-%{version} -p1
# Build the library and its JUnit integrations without deployment modules.
%pom_disable_module greenmail-standalone
%pom_disable_module greenmail-webapp
%pom_disable_module greenmail-spring
%pom_remove_dep :jersey-bom
%pom_add_dep org.bouncycastle:bcpkix-jdk18on:any:test greenmail-core
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='surefire-fix-for-jdk-modules']"
%pom_change_dep com.sun.mail:jakarta.mail com.sun.mail:javax.mail . greenmail-core
%pom_change_dep org.slf4j:slf4j-log4j12 org.slf4j:slf4j-reload4j . greenmail-core greenmail-junit4 greenmail-junit5

# Set the release string in the Java source instead of modifying bytecode.
%pom_remove_plugin :inject-maven-plugin greenmail-core
sed -i 's/return "<replaced>";/return "%{version}";/' \
    greenmail-core/src/main/java/com/icegreen/greenmail/server/BuildInfo.java

# Use the JDK tool with upstream's settings for the local test server.
%pom_remove_plugin :keytool-maven-plugin greenmail-core
mkdir -p greenmail-core/src/main/resources
keytool -genkeypair -alias greenmail -keyalg RSA -keysize 2048 -sigalg SHA256withRSA \
    -dname 'CN=GreenMail selfsigned Test Certificate, OU=GreenMail, O=Icegreen Technologies, C=US' \
    -validity 825 -storetype pkcs12 -storepass changeit -keypass changeit \
    -keystore greenmail-core/src/main/resources/greenmail.p12

%mvn_package :greenmail-junit4 junit4
%mvn_package :greenmail-junit5 junit5

%files -f .mfiles
%doc README.md
%license license.txt

%files junit4 -f .mfiles-junit4
%license license.txt

%files junit5 -f .mfiles-junit5
%license license.txt

%changelog
%autochangelog
