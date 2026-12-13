# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global revision 62d00fcf1eda

Name:           nimbus-jose-jwt
Version:        10.9.1
Release:        %autorelease
Summary:        Java implementation of JSON Object Signing and Encryption and JSON Web Tokens
License:        Apache-2.0
URL:            https://connect2id.com/products/nimbus-jose-jwt
#!RemoteAsset:  sha256:430d0895e30272403924a590c9e9a9e47dbf1459660699bb405bbef18d66fa35
Source0:        https://bitbucket.org/connect2id/%{name}/get/%{version}.tar.gz#/%{name}-%{version}.tar.gz
Patch2000:      2000-await-scheduled-refresh-completion.patch
Patch2001:      2001-bound-cache-timestamp-by-put-call.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.crypto.tink:tink)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.jadler:jadler-all)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.bitbucket.b_c:jose4j)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
Nimbus JOSE + JWT implements JSON Web Signature, JSON Web Encryption,
JSON Web Key and JSON Web Token for Java applications.

%prep
%autosetup -n connect2id-%{name}-%{revision} -p1
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-deploy-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin
%pom_xpath_remove pom:manifestEntries/pom:Build-Date
%pom_xpath_set pom:manifestEntries/pom:Build-Number %{revision}

# Resolve Gson and JCIP from the distribution on both the class path
# and module path. Keep the optional cryptography providers optional.
%pom_remove_plugin :maven-shade-plugin
find src/main/java/com/nimbusds/jose/shaded -name Placeholder.java -delete
%pom_xpath_remove "pom:dependency[pom:artifactId='gson' or pom:artifactId='jcip-annotations']/pom:optional"
%pom_xpath_set pom:instructions/pom:Import-Package 'com.google.crypto.tink.*;resolution:=optional,org.bouncycastle.*;resolution:=optional,*'
sed -i -e '/\/\/ shaded:/d' -e 's/requires static com.google.gson/requires com.google.gson/' \
    -e 's/requires static jcip.annotations/requires jcip.annotations/' src/main/java9/module-info.java

# JDK 25 omits the trailing exclamation mark in the AEAD tag error.
sed -i '/Tag mismatch!"/s/Tag mismatch!", e.getMessage()/Tag mismatch", e.getMessage().replaceFirst("!$", "")/' \
    src/test/java/com/nimbusds/jose/{crypto/RSA1_5Test,proc/DefaultJOSEProcessorTest}.java

%files -f .mfiles
%doc README.md CHANGELOG.txt SECURITY-CHANGELOG.txt
%license LICENSE.txt COPYRIGHT.txt

%changelog
%autochangelog
