# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-sdk-java-v2
Version:        2.61.4
Release:        %autorelease
Summary:        AWS SDK for Java 2.x service clients
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-java-v2
VCS:            git:https://github.com/aws/aws-sdk-java-v2.git
#!RemoteAsset:  sha256:ec767f6852c73fb0e854dabdb3bdd4eb4f05ac993edd4b51ffeb8b108b307fa2
Source0:        https://codeload.github.com/aws/aws-sdk-java-v2/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DskipTests=true

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson.jr:jackson-jr-objects)
BuildRequires:  mvn(com.fasterxml.jackson.jr:jackson-jr-stree)
BuildRequires:  mvn(com.squareup:javapoet)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-resolver)
BuildRequires:  mvn(io.netty:netty-resolver-dns)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(software.amazon.awssdk.crt:aws-crt)

%description
The AWS SDK provides service clients, authentication, HTTP transports
and transfer management for Java applications that use Amazon S3,
KMS, STS, Kinesis, DynamoDB and Secrets Manager.

%prep
%autosetup
# Build the transitive closure of the SDK services used by the distribution.
%pom_xpath_remove "pom:modules/pom:module[not(.='core' or .='services' or .='services-custom' or .='bom' or .='bom-internal' or .='codegen' or .='http-client-spi' or .='http-clients' or .='codegen-maven-plugin' or .='metric-publishers' or .='utils' or .='utils-lite' or .='codegen-lite' or .='codegen-lite-maven-plugin' or .='third-party' or .='test/ruleset-testing-core')]" .
%pom_xpath_remove "pom:modules/pom:module[not(.='annotations' or .='arns' or .='auth' or .='identity-spi' or .='http-auth-spi' or .='http-auth' or .='http-auth-aws' or .='http-auth-aws-crt' or .='http-auth-aws-eventstream' or .='eventstream' or .='sdk-core' or .='aws-core' or .='profiles' or .='regions' or .='protocols' or .='metrics-spi' or .='json-utils' or .='endpoints-spi' or .='crt-core' or .='retries-spi' or .='retries' or .='checksums-spi' or .='checksums')]" core
%pom_xpath_remove "pom:modules/pom:module[not(.='apache-client' or .='netty-nio-client' or .='url-connection-client' or .='aws-crt-client' or .='apache5-client')]" http-clients
%pom_xpath_remove "pom:modules/pom:module[not(.='cloudwatch-metric-publisher')]" metric-publishers
%pom_xpath_remove "pom:modules/pom:module[not(.='cloudwatch' or .='dynamodb' or .='iam' or .='kinesis' or .='kms' or .='s3' or .='s3control' or .='sts' or .='secretsmanager')]" services
%pom_xpath_remove "pom:modules/pom:module[not(.='s3-transfer-manager')]" services-custom
%pom_xpath_remove "pom:modules/pom:module[not(.='third-party-jackson-core' or .='third-party-jackson-dataformat-cbor')]" third-party

# Maven 3.10 rejects the duplicate JUnit test dependency in Apache Client.
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:artifactId='junit-jupiter'][2]" http-clients/apache-client

# The Maven 3 API includes the former standalone maven-project classes.
%pom_change_dep :maven-project org.apache.maven:maven-core:3.0 codegen-maven-plugin codegen-lite-maven-plugin
%pom_xpath_set 'pom:properties/pom:junit5.version' 5.14.2
# Neither the test server nor its BOM is used by the Netty HTTP client.
%pom_xpath_remove "pom:dependency[pom:groupId='org.eclipse.jetty']" http-clients/netty-nio-client

# Keep both SDK generators. Their final Eclipse IDE formatting pass has
# no effect on the generated clients, models or service descriptors.
for gen in codegen codegen-lite; do
    %pom_remove_dep org.eclipse.jdt:org.eclipse.jdt.core "$gen"
    %pom_remove_dep org.eclipse.text:org.eclipse.text "$gen"
    rm "$(find "$gen/src/main/java" -name JavaCodeFormatter.java)"
    sed -i -e 's/new UnusedImportRemover(), new JavaCodeFormatter()/new UnusedImportRemover()/' \
        -e '/new UnusedImportRemover(),$/ {N;s/new UnusedImportRemover(),\s*new JavaCodeFormatter()/new UnusedImportRemover()/;}' \
        "$(find "$gen/src/main/java" -name CodeWriter.java)"
done

# A single version substitution is the complete Velocity template.
%pom_remove_plugin :maven-velocity-plugin core/sdk-core
version_path=software/amazon/awssdk/core/util
sed 's/${sdkVersion}/%{version}/g' \
    "core/sdk-core/src/main/resources/$version_path/VersionInfo.java.vm" \
    > "core/sdk-core/src/main/java/$version_path/VersionInfo.java"

# The generator links rule fixtures. Use the SDK's own Reactive Streams
# publisher for their empty input and keep generator internals out of the RPM.
%pom_change_dep io.reactivex.rxjava3:rxjava software.amazon.awssdk:sdk-core:%{version} test/ruleset-testing-core
sed -i 's/import io.reactivex.rxjava3.core.Flowable;/import software.amazon.awssdk.core.async.SdkPublisher;/;s/Flowable.empty()/SdkPublisher.fromIterable(java.util.Collections.emptyList())/' \
    test/ruleset-testing-core/src/main/java/software/amazon/awssdk/core/rules/testing/util/EmptyPublisher.java
%mvn_package :ruleset-testing-core __noinstall
%mvn_package :codegen* __noinstall

# Release checks and Maven wrapper maintenance are not build steps.
%pom_remove_plugin :maven-archetype-plugin
%pom_remove_plugin :versions-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin . third-party/third-party-jackson-core third-party/third-party-jackson-dataformat-cbor services-custom/s3-transfer-manager
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
# Skip the test provider attached to the parent build.
%pom_remove_plugin -r :maven-surefire-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :maven-wrapper-plugin

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
