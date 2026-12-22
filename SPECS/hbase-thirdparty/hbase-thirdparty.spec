# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Netty native libraries are already packaged inside the relocated JARs.
%global debug_package %{nil}
%global protobuf_version 37.1
%global thrift_version 0.24.0

Name:           hbase-thirdparty
Version:        4.1.15
Release:        %autorelease
Summary:        Relocated Java libraries for Apache HBase
License:        Apache-2.0 AND BSD-3-Clause AND EPL-2.0 AND MIT
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase-thirdparty.git
#!RemoteAsset:  sha256:1b917a8c8a6554f0fb520ab1d4ce2f9e6d7563acaeb01284fe24a6a1d3d20da0
Source0:        https://archive.apache.org/dist/hbase/hbase-thirdparty-%{version}/hbase-thirdparty-%{version}-src.tar.gz
#!RemoteAsset:  sha256:860ce50b453364b758cec7edd13d9adbb999e00eca5a535bc5bbe5c0d2e7cb61
Source1:        https://github.com/protocolbuffers/protobuf/releases/download/v%{protobuf_version}/protobuf-%{protobuf_version}.tar.gz
#!RemoteAsset:  sha256:d3a60676b1df3fb9850f6ce1e8a3df9a0efac036ceb4bce8ce46ee3eca735d2d
Source2:        https://codeload.github.com/apache/thrift/tar.gz/refs/tags/v%{thrift_version}#/thrift-v%{thrift_version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
# The hbase-noop-htrace integration tests require hbase-shaded-testing-util,
# which is built from HBase after this package. Build all library modules.
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  patch
BuildRequires:  unzip
# Generated messages check their runtime against the compiler version.
BuildRequires:  protobuf-devel = %{protobuf_version}
BuildRequires:  mvn(org.apache:apache:pom:30)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)

BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(com.google.protobuf:protobuf-java-util)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(io.netty:netty-all)
BuildRequires:  mvn(io.netty:netty-tcnative-boringssl-static::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.netty:netty-tcnative-classes)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io)
BuildRequires:  mvn(org.eclipse.jetty:jetty-jmx)
BuildRequires:  mvn(org.eclipse.jetty:jetty-security)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax)
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp)
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client)
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server)
BuildRequires:  mvn(org.glassfish.jersey.inject:jersey-hk2)
BuildRequires:  mvn(org.glassfish.jersey.media:jersey-media-jaxb)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.slf4j:slf4j-api)

# The Jetty 12 modules share several artifact IDs with the Jetty 9 module.
BuildRequires:  mvn(org.eclipse.jetty.ee:jetty-ee-webapp)
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-nested)
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-security)
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-servlet)
BuildRequires:  mvn(org.eclipse.jetty.ee8:jetty-ee8-webapp)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-jmx:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-security:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-session)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax:12)
BuildRequires:  mvn(org.eclipse.jetty:jetty-xml:12)

%patchlist
# Remove unused class initialization wrappers for JDK 25.
2003-drop-unused-unsafe-initialization-methods.patch
# Rebase the HBase ByteInput integration on Protobuf 37.
2004-rebase-byte-input-on-protobuf-37.patch
# Decode packed primitive fields from HBase ByteInput.
2005-decode-packed-fields-from-byte-input.patch

%description
Apache HBase uses these relocated libraries to isolate their classes from
applications that use the same dependencies.

%package jetty12
Summary:        Relocated Jetty 12 libraries for Apache HBase
BuildArch:      noarch
Requires:       mvn(javax.servlet:javax.servlet-api)

%description jetty12
The Jetty 12 core and EE8 modules allow HBase to embed Jetty 12 alongside
applications that use a different servlet container.

%prep
%setup -q -n hbase-thirdparty-%{version} -a 1 -a 2
%patch -P 0 -p1
%patch -P 1 -p1

# Prepare the two upstream source trees directly for HBase's relocation patches.
%pom_remove_plugin -r :maven-source-plugin
for module in hbase-shaded-protobuf hbase-shaded-thrift; do
    %pom_remove_plugin :maven-clean-plugin "$module"
    %pom_remove_plugin :maven-dependency-plugin "$module"
    %pom_remove_plugin :maven-patch-plugin "$module"
done
%pom_xpath_set pom:properties/pom:protobuf.version 4.%{protobuf_version}

proto=protobuf-%{protobuf_version}
dest=hbase-shaded-protobuf/src/main
cp -a "$proto/java/core/src/main/java" "$dest/"
cp -a "$proto/java/core/src/main/resources" "$dest/"
for schema in any api descriptor duration empty field_mask source_context struct timestamp type wrappers compiler/plugin; do
    install -Dpm0644 "$proto/src/google/protobuf/$schema.proto" "$dest/resources/google/protobuf/$schema.proto"
done
protoc -I"$dest/resources" --java_out="$dest/java" "$dest"/resources/google/protobuf/{*,compiler/plugin}.proto
cp -p "$proto/LICENSE" LICENSE-protobuf

thrift=thrift-%{thrift_version}
dest=hbase-shaded-thrift/src/main
cp -a "$thrift/lib/java/src/main/java" "$dest/"
install -Dpm0644 "$thrift/LICENSE" "$dest/resources/META-INF/LICENSE.txt"
install -Dpm0644 "$thrift/NOTICE" "$dest/resources/META-INF/NOTICE.txt"
cp -p "$thrift/LICENSE" LICENSE-thrift
cp -p "$thrift/NOTICE" NOTICE-thrift
for module in hbase-shaded-protobuf hbase-shaded-thrift; do
    for change in "$module"/src/main/patches/*.patch; do
        patch -d "$module" -p1 < "$change"
    done
done

# ByteInputDecoder is introduced by the HBase patches above.
%patch -P 2 -p1

# Use the installed JDK and skip upstream release validation and formatting.
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']"

# Compile sources using the Unsafe API with source and target set to Java 8.
%pom_xpath_remove pom:properties/pom:maven.compiler.release
%pom_xpath_inject pom:properties '
    <maven.compiler.source>${java.release.version}</maven.compiler.source>
    <maven.compiler.target>${java.release.version}</maven.compiler.target>'

# Use the same JSR 330 API as HK2 and Jersey. Keep it outside the shaded JAR.
%pom_change_dep org.glassfish.hk2.external:jakarta.inject javax.inject:javax.inject:any hbase-shaded-jersey
%pom_xpath_set "pom:exclude[.='org.glassfish.hk2.external:jakarta.inject']" javax.inject:javax.inject hbase-shaded-jersey

# Use the source-built Netty JNI artifact for the OBS worker architecture.
%pom_xpath_inject "pom:dependencies/pom:dependency[pom:artifactId='netty-tcnative-boringssl-static']" \
    '<classifier>linux-%{_target_cpu}</classifier><exclusions><exclusion><groupId>io.netty</groupId><artifactId>netty-tcnative-boringssl-static</artifactId></exclusion></exclusions>' hbase-shaded-netty-tcnative

# Jetty 12.1 moved WebAppClassLoading to the EE web application module.
%pom_xpath_set pom:properties/pom:jetty-12-plus.version 12
%pom_change_dep org.eclipse.jetty:jetty-ee org.eclipse.jetty.ee:jetty-ee-webapp:any \
    hbase-shaded-jetty-12-plus-core hbase-shaded-jetty-12-plus-ee8

# The shaded libraries do not export Jetty's original OSGi packages.
# Keep the container Servlet API external and avoid empty source JARs.
for module in hbase-shaded-jetty-12-plus-{core,ee8}; do
    %pom_xpath_inject "pom:configuration[pom:artifactSet]" '
        <filters><filter><artifact>org.eclipse.jetty*:*</artifact>
        <excludes><exclude>META-INF/MANIFEST.MF</exclude></excludes>
        </filter></filters>' "$module"
    %pom_xpath_set pom:createSourcesJar false "$module"
done
%pom_xpath_inject pom:artifactSet/pom:excludes '<exclude>javax.servlet:javax.servlet-api</exclude>' \
    hbase-shaded-jetty-12-plus-ee8

%build -p
%mvn_package ':hbase-shaded-jetty-12-plus-*' jetty12

%build -a
# Embedded Jetty needs the relocated service providers to load WEB-INF/web.xml.
unzip -p hbase-shaded-jetty-12-plus-ee8/target/hbase-shaded-jetty-12-plus-ee8-%{version}.jar \
    META-INF/services/org.apache.hbase.thirdparty.org.eclipse.jetty.ee8.webapp.Configuration | \
    grep -Fx 'org.apache.hbase.thirdparty.org.eclipse.jetty.ee8.webapp.WebXmlConfiguration'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt LICENSE-protobuf LICENSE-thrift NOTICE-thrift

%files jetty12 -f .mfiles-jetty12
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
