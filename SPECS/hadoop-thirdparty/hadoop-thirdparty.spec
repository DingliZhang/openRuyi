# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hadoop-thirdparty
Version:        1.5.0
Release:        %autorelease
Summary:        Relocated Java libraries for Apache Hadoop
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop-thirdparty.git
#!RemoteAsset:  sha256:b9495bc00e17bcc4faabc77b040be81c7cd55a50c8d0eed333655e52710b19b9
Source0:        https://downloads.apache.org/hadoop/thirdparty/thirdparty-%{version}/hadoop-thirdparty-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(org.apache:apache:pom:21)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.avro:avro:1.11.4)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

Provides:       bundled(avro) = 1.11.4
Provides:       bundled(guava) = 33.4.8
Provides:       bundled(protobuf-java) = 3.25.5

%description
Apache Hadoop uses these relocated versions of Avro, Guava, and Protocol
Buffers to isolate their classes from applications that use the same libraries.

%prep
%autosetup -n hadoop-thirdparty-%{version}-src
%pom_remove_plugin org.apache.rat:apache-rat-plugin
%pom_remove_plugin org.apache.felix:maven-bundle-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-site-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-enforcer-plugin
%pom_remove_plugin org.owasp:dependency-check-maven

%build
%mvn_build -j

%install
%mvn_install

%check
jar tf hadoop-shaded-guava/target/hadoop-shaded-guava-%{version}.jar > guava-contents
grep -Fx 'org/apache/hadoop/thirdparty/com/google/common/collect/ImmutableList.class' guava-contents
jar tf hadoop-shaded-protobuf_3_25/target/hadoop-shaded-protobuf_3_25-%{version}.jar > protobuf-contents
grep -Fx 'org/apache/hadoop/thirdparty/protobuf/ByteString.class' protobuf-contents
jar tf hadoop-shaded-avro_1_11/target/hadoop-shaded-avro_1_11-%{version}.jar > avro-contents
grep -Fx 'org/apache/hadoop/thirdparty/avro/Schema.class' avro-contents

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/

%changelog
%autochangelog
