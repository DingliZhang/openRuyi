# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flavor @BUILD_FLAVOR@%{nil}
%global protobuf_version 4.34.0
%global thrift_version   0.23.0
%global netty_version    4.1.131.Final
%global tcnative_version 2.0.75.Final
%global jetty_version    9.4.58.v20250814
%global jetty12_version  12.0.32
%global jersey_version   2.47

%if "%{flavor}" == "jetty12"
%global hbase_thirdparty_suffix -jetty12
%endif

Name:           hbase-thirdparty%{?hbase_thirdparty_suffix}
Version:        4.1.14
Release:        %autorelease
Summary:        Relocated Java libraries for Apache HBase
License:        Apache-2.0 AND BSD-3-Clause AND EPL-2.0 AND MIT
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase-thirdparty.git
#!RemoteAsset:  sha256:6e0c6cc3d685a5c6e85acaae555127a846a8c3c136c55fc0d314418df0b1f290
Source0:        https://archive.apache.org/dist/hbase/hbase-thirdparty-%{version}/hbase-thirdparty-%{version}-src.tar.gz
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:30)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)

%if "%{flavor}" == "jetty12"
BuildArch:      noarch
BuildOption(build):  -j -- -pl :hbase-shaded-jetty-12-plus-core,:hbase-shaded-jetty-12-plus-ee8

BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-nested) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-security) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-servlet) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-webapp) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-ee) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-io) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-jmx) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-security) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-session) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = %{jetty12_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-xml) = %{jetty12_version}
%else
# The no-op HTrace integration tests require the matching HBase distribution.
BuildOption(build):  -j -f -- -Dmaven.compiler.release=

BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:%{protobuf_version})
BuildRequires:  mvn(com.google.protobuf:protobuf-java::sources:%{protobuf_version})
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util:%{protobuf_version})
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.netty:netty-all) = %{netty_version}
# OBS resolves the classifier before RPM defines the target architecture macro.
%ifarch riscv64
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-riscv64:) = %{tcnative_version}
%elifarch x86_64
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-x86_64:) = %{tcnative_version}
%else
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-%{_arch}:) = %{tcnative_version}
%endif
BuildRequires:  mvn(io.netty:netty-tcnative-classes) = %{tcnative_version}
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 1.3.5
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api) = 2.0.2
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-patch-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.thrift:libthrift::sources:%{thrift_version})
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-io) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-jmx) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-security) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp) = %{jetty_version}
BuildRequires:  mvn(org.glassfish.hk2.external:jakarta.inject)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2) = %{jersey_version}
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-jaxb) = %{jersey_version}
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
Apache HBase uses these relocated libraries to isolate their classes from
applications that use the same dependencies.

%prep
%autosetup -n hbase-thirdparty-%{version}

# Use the installed JDK and skip upstream release validation and formatting.
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']"

%if "%{flavor}" != "jetty12"
%pom_disable_module hbase-shaded-jetty-12-plus-core
%pom_disable_module hbase-shaded-jetty-12-plus-ee8

# Compile sources using the Unsafe API with source and target set to Java 8.
%pom_xpath_remove pom:properties/pom:maven.compiler.release

# Use the source-built Netty JNI artifact for the OBS worker architecture.
%pom_xpath_inject "pom:dependencies/pom:dependency[pom:artifactId='netty-tcnative-boringssl-static']" \
    '<classifier>linux-%{_arch}</classifier><exclusions><exclusion><groupId>io.netty</groupId><artifactId>netty-tcnative-boringssl-static</artifactId></exclusion></exclusions>' hbase-shaded-netty-tcnative
sed -i -e '/<move .*libnetty_tcnative_linux_aarch_64.so/d' \
    -e '/<move .*libnetty_tcnative_osx_/d' \
    -e 's/linux_x86_64\.so/linux_%{_arch}.so/g' hbase-shaded-netty-tcnative/pom.xml
%endif

%build -p
%mvn_compat_version 'org.apache.hbase.thirdparty:*' %{version}

%check
%if "%{flavor}" == "jetty12"
test -s hbase-shaded-jetty-12-plus-core/target/hbase-shaded-jetty-12-plus-core-%{version}.jar
test -s hbase-shaded-jetty-12-plus-ee8/target/hbase-shaded-jetty-12-plus-ee8-%{version}.jar
%else
jar tf hbase-shaded-miscellaneous/target/hbase-shaded-miscellaneous-%{version}.jar > shaded-miscellaneous-contents
grep -Fx 'org/apache/hbase/thirdparty/com/google/common/collect/ImmutableList.class' shaded-miscellaneous-contents
grep -Fx 'org/apache/hbase/thirdparty/com/google/common/util/concurrent/internal/InternalFutureFailureAccess.class' shaded-miscellaneous-contents
jar tf hbase-shaded-protobuf/target/hbase-shaded-protobuf-%{version}.jar | \
    grep -Fx 'org/apache/hbase/thirdparty/com/google/protobuf/ByteString.class'
jar tf hbase-shaded-netty-tcnative/target/hbase-shaded-netty-tcnative-%{version}.jar | \
    grep -E '^META-INF/native/.*%{_arch}.*\.so$'
%endif

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
