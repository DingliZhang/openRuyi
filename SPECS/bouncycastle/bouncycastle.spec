# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global tag r1rv87

Name:           bouncycastle
Version:        1.87
Release:        %autorelease
Summary:        Bouncy Castle cryptographic libraries for Java
License:        MIT
URL:            https://www.bouncycastle.org/
VCS:            git:https://github.com/bcgit/bc-java.git
#!RemoteAsset:  sha256:5521409ea4f2528f355f10b2c7576e81de34aa3700ca7bf6e7410274a3fe5f8a
Source0:        https://codeload.github.com/bcgit/bc-java/tar.gz/refs/tags/%{tag}#/bc-java-%{tag}.tar.gz
#!RemoteAsset:  sha256:5f47acac9808ce09227323c51fb0d2301b1a985bfb8fb8eefdfd3c0dd9825a0c
Source1:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcprov-jdk18on/%{version}/bcprov-jdk18on-%{version}.pom
#!RemoteAsset:  sha256:0216c10db1dba65ba7c0296b5fccdf500a1658857a4922d71fa467d9e3bfe534
Source2:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcutil-jdk18on/%{version}/bcutil-jdk18on-%{version}.pom
#!RemoteAsset:  sha256:885903ce260189835347570ee4074d94d8fe5b37a28d27125d74809d6550bc7e
Source3:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcpkix-jdk18on/%{version}/bcpkix-jdk18on-%{version}.pom
#!RemoteAsset:  sha256:b1860017399e5cba0ccf556617388a83726d9f4e6d52b173ba9ccdab9cdca9cf
Source4:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcpg-jdk18on/%{version}/bcpg-jdk18on-%{version}.pom
#!RemoteAsset:  sha256:0849feeed6878ce2c7365868b15968f1c1fc9b88f92f9918cbf2c4671a82b6e2
Source5:        https://maven.aliyun.com/repository/central/org/bouncycastle/bctls-jdk18on/%{version}/bctls-jdk18on-%{version}.pom
#!RemoteAsset:  sha256:f271c011fdb18ee742a2f6e7ce31288847f76f1d1bb6b33ffe23766740b6c393
Source6:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcmail-jdk18on/%{version}/bcmail-jdk18on-%{version}.pom
#!RemoteAsset:  sha256:1dfdb6932639534eec61ed1cdc8e9dc9a022bf1509fa78c400ea5be8db5e3143
Source7:        https://codeload.github.com/bcgit/bc-test-data/tar.gz/refs/tags/%{tag}#/bc-test-data-%{tag}.tar.gz
Source8:        bouncycastle-reactor.pom
Source9:        multi-release.xml
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:javax.activation)
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(com.unboundid:unboundid-ldapsdk)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
The Bouncy Castle provider implements the Java Cryptography Architecture
and includes the lightweight cryptographic API.

%package util
Summary:        Bouncy Castle ASN.1, OER and CBOR utilities

%description util
This module provides Bouncy Castle's ASN.1, OER and CBOR utilities.

%package pkix
Summary:        Bouncy Castle PKIX, CMS, certificate and key management

%description pkix
This module provides Bouncy Castle's PKIX, CMS, certificate and key management.

%package pg
Summary:        Bouncy Castle OpenPGP API

%description pg
This module provides Bouncy Castle's OpenPGP API.

%package tls
Summary:        Bouncy Castle TLS and JSSE implementations

%description tls
This module provides Bouncy Castle's TLS and JSSE implementations.

%package mail
Summary:        Bouncy Castle S/MIME support for JavaMail

%description mail
This module provides Bouncy Castle's S/MIME support for JavaMail.

%prep
%autosetup -n bc-java-%{tag} -a 7
find . -type f -name '*.jar' -delete
cp -p %{SOURCE8} pom.xml
cp -p %{SOURCE9} multi-release.xml
# The provider includes the lightweight API and the versioned Pack class.
cp -pr core/src/main/{java,jdk23} prov/src/main/
cp -pr core/src/test/{java,resources} prov/src/test/
cp -pr tls/src/main/jdk1.5/. tls/src/main/java/
# Use the installed JavaMail and Activation module names.
sed -i -e '/requires static mail;/d' -e '/requires static activation;/d' mail/src/main/jdk1.9/module-info.java
cp -p %{SOURCE1} prov/pom.xml
cp -p %{SOURCE2} util/pom.xml
cp -p %{SOURCE3} pkix/pom.xml
cp -p %{SOURCE4} pg/pom.xml
cp -p %{SOURCE5} tls/pom.xml
cp -p %{SOURCE6} mail/pom.xml

%pom_add_dep com.unboundid:unboundid-ldapsdk::test prov
%pom_add_dep com.sun.mail:javax.mail mail
%pom_add_dep com.sun.activation:javax.activation mail
%pom_add_dep org.bouncycastle:bcpkix-jdk18on:%{version}:test tls

# The release POMs describe the dependencies. Mirror the upstream Gradle
# source sets and AllTest suites using the distribution Maven plugins.
for module in prov util pkix pg tls mail; do
    %pom_add_dep junit:junit::test "$module"
    %pom_add_plugin :maven-surefire-plugin "$module" '
      <configuration>
        <includes><include>**/AllTest*.java</include></includes>
        <reuseForks>false</reuseForks>
        <argLine>-Xmx1536m -Dtest.java.version.prefix=any</argLine>
      </configuration>'
    %pom_add_plugin :maven-antrun-plugin "$module" '
      <executions><execution><id>multi-release</id><phase>prepare-package</phase>
        <goals><goal>run</goal></goals>
        <configuration><target>
          <property name="module.path" refid="maven.compile.classpath"/>
          <ant antfile="../multi-release.xml" dir="${project.basedir}" target="compile"/>
        </target></configuration>
      </execution></executions>'
    %pom_add_plugin org.apache.felix:maven-bundle-plugin "$module" '
      <executions><execution><phase>process-classes</phase><goals><goal>manifest</goal></goals></execution></executions>
      <configuration><instructions>
        <Bundle-SymbolicName>bc'"$module"'</Bundle-SymbolicName>
        <Multi-Release>true</Multi-Release>
        <Export-Package>!org.bouncycastle.internal.*,org.bouncycastle.*;version=%{version}</Export-Package>
        <_noextraheaders>true</_noextraheaders>
      </instructions></configuration>'
    %pom_add_plugin :maven-jar-plugin "$module" '
      <configuration><archive>
        <manifestFile>${project.build.outputDirectory}/META-INF/MANIFEST.MF</manifestFile>
      </archive></configuration>'
    %mvn_file ":bc$module-jdk18on" "bc$module"
    if test "$module" != prov; then
        %mvn_package ":bc$module-jdk18on" "$module"
    fi
done
# OpenPGP uses a larger test heap for Argon2, matching pg/build.gradle.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:argLine" \
    " -Xmx3g -Dtest.java.version.prefix=any" pg
%mvn_package :bouncycastle-reactor __noinstall

%build -p
export BC_TEST_DATA_HOME="$PWD/bc-test-data-%{tag}"

%files -f .mfiles
%doc README.md
%license LICENSE.md

%files util -f .mfiles-util
%license LICENSE.md

%files pkix -f .mfiles-pkix
%license LICENSE.md

%files pg -f .mfiles-pg
%license LICENSE.md

%files tls -f .mfiles-tls
%license LICENSE.md

%files mail -f .mfiles-mail
%license LICENSE.md

%changelog
%autochangelog
