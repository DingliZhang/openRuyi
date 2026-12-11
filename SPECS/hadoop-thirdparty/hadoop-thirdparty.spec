# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global avro_version     1.11.5
%global guava_version    33.4.8
%global protobuf_version 3.25.5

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
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava:%{guava_version}-jre)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:%{protobuf_version})
BuildRequires:  mvn(org.apache:apache:pom:21)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.avro:avro:%{avro_version})
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

Provides:       bundled(avro) = %{avro_version}
Provides:       bundled(guava) = %{guava_version}
Provides:       bundled(protobuf-java) = %{protobuf_version}

%description
Apache Hadoop uses these relocated versions of Avro, Guava, and Protocol
Buffers to isolate their classes from applications that use the same libraries.

%prep
%autosetup -n hadoop-thirdparty-%{version}-src

# Use the same Avro 1.11 patch release as Hadoop 3.5.0.
%pom_xpath_set pom:properties/pom:avro.version %{avro_version}

# These modules produce shaded JARs. The other plugins here serve upstream
# release validation, reporting, or OSGi packaging for other project types.
%pom_remove_plugin :dependency-check-maven
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin org.apache.rat:apache-rat-plugin

%build -p
%mvn_compat_version 'org.apache.hadoop.thirdparty:*' %{version}

%check
jar tf hadoop-shaded-guava/target/hadoop-shaded-guava-%{version}.jar > guava-contents
grep -Fx 'org/apache/hadoop/thirdparty/com/google/common/collect/ImmutableList.class' guava-contents
grep -Fx 'org/apache/hadoop/thirdparty/com/google/common/util/concurrent/internal/InternalFutureFailureAccess.class' guava-contents
test -z "$(grep -E '^com/google/common/' guava-contents)"

jar tf hadoop-shaded-protobuf_3_25/target/hadoop-shaded-protobuf_3_25-%{version}.jar > protobuf-contents
grep -Fx 'org/apache/hadoop/thirdparty/protobuf/ByteString.class' protobuf-contents
test -z "$(grep -E '^com/google/protobuf/' protobuf-contents)"

jar tf hadoop-shaded-avro_1_11/target/hadoop-shaded-avro_1_11-%{version}.jar > avro-contents
grep -Fx 'org/apache/hadoop/thirdparty/avro/Schema.class' avro-contents
test -z "$(grep -E '^org/apache/avro/' avro-contents)"

for contents in guava-contents protobuf-contents avro-contents; do
    grep -Fx 'META-INF/LICENSE.txt' "$contents"
    grep -Fx 'META-INF/NOTICE.txt' "$contents"
done

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/

%changelog
%autochangelog
