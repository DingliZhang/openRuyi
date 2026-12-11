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
#!RemoteAsset:  sha256:1be36f7a7fcb09e986daaa1df88f07273b13b7657d9bdbae1afcc8691d4f4094
Source1:        https://maven.aliyun.com/repository/central/com/rabbitmq/amqp-client/%{version}/amqp-client-%{version}-sources.jar
Source2:        amqp-client.mf

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  unzip

%description
Java implementation of the AMQP 0-9-1 client API used by Dropwizard Metrics.

%prep
%autosetup -n rabbitmq-java-client-rabbitmq_v3_6_6
# The published source archive includes the Java protocol classes generated at release.
unzip -oq %{SOURCE1} com/rabbitmq/client/AMQP.java com/rabbitmq/client/impl/AMQImpl.java \
    -d src/main/java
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

%check
jar tf target/amqp-client-%{version}.jar | grep -Fx 'com/rabbitmq/client/DefaultSocketConfigurator.class'
unzip -p target/amqp-client-%{version}.jar version.properties | \
    grep -Fx 'com.rabbitmq.client.version = %{version}'
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-APACHE2 LICENSE-GPL2 LICENSE-MPL-RabbitMQ

%changelog
%autochangelog
