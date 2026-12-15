# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rabbitmq-java-client-3.6
Version:        3.6.6
Release:        %autorelease
Summary:        RabbitMQ Java client for legacy Metrics reporters
License:        Apache-2.0
URL:            https://github.com/rabbitmq/rabbitmq-java-client
VCS:            git:https://github.com/rabbitmq/rabbitmq-java-client.git
#!RemoteAsset:  sha256:ce05abc1818ac6e4c3e643591ca2f1eb448f0cd86cc0e1eb0a78c11f06bf5f00
Source0:        https://codeload.github.com/rabbitmq/rabbitmq-java-client/tar.gz/refs/tags/rabbitmq_v3_6_6#/rabbitmq-java-client-%{version}.tar.gz
#!RemoteAsset:  sha256:74e945c6a353905cadd654b789034fdde335b8b5110dce5f67f544d7b8f7a4df
Source1:        https://codeload.github.com/rabbitmq/rabbitmq-codegen/tar.gz/refs/tags/rabbitmq_v3_6_6#/rabbitmq-codegen-%{version}.tar.gz
Source2:        amqp-client.mf

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  python3

%description
Java implementation of the AMQP 0-9-1 client API used by Dropwizard Metrics.

%prep
%autosetup -n rabbitmq-java-client-rabbitmq_v3_6_6 -a 1
# Run the client's generator against the protocol specification from the same release.
mv rabbitmq-codegen-rabbitmq_v3_6_6 codegen
sed -i '1s|^#!.*|#!/usr/bin/python3|' codegen.py
./codegen.py header codegen/amqp-rabbitmq-0.9.1.json src/main/java/com/rabbitmq/client/AMQP.java
./codegen.py body codegen/amqp-rabbitmq-0.9.1.json src/main/java/com/rabbitmq/client/impl/AMQImpl.java
sed -i 's/\${project\.version}/%{version}/' src/main/resources/version.properties
install -pm 0644 %{SOURCE2} .

%pom_xpath_set pom:project/pom:version %{version}
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
%pom_remove_dep commons-cli:commons-cli
%pom_change_dep junit:junit junit:junit:4.13.2:test
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>amqp-client.mf</manifestFile></archive></configuration>'

# Exercise the released wire types and URI parser without starting a broker.
sed -i 's/class AmqpUriTest extends BrokerTestCase/class AmqpUriTest/' \
    src/test/java/com/rabbitmq/client/test/AmqpUriTest.java
test_configuration='<configuration><testIncludes>
    <testInclude>**/AmqpUriTest.java</testInclude>
    <testInclude>**/ClonePropertiesTest.java</testInclude>
    <testInclude>**/JSONReadWriteTest.java</testInclude>
    <testInclude>**/LongStringTest.java</testInclude>
    <testInclude>**/TableTest.java</testInclude>
    <testInclude>**/TruncatedInputStreamTest.java</testInclude>
    <testInclude>**/ValueOrExceptionTest.java</testInclude>
</testIncludes></configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . "$test_configuration"

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-APACHE2 LICENSE-GPL2 LICENSE-MPL-RabbitMQ

%changelog
%autochangelog
