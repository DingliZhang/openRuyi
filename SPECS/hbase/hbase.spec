# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The shaded client and MapReduce JARs contain Linux JNI libraries.
%global debug_package %{nil}
%global hbase_home %{_libexecdir}/hbase

Name:           hbase
Version:        3.0.1
Release:        %autorelease
Summary:        Distributed column-family data store
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase.git
#!RemoteAsset:  sha256:1c0464caf754e58f24490760b9addd926d5f9ca0f75e491b48b78dedb4923c82
Source0:        https://downloads.apache.org/hbase/%{version}/hbase-%{version}-src.tar.gz
Source1:        hbase-launcher
# Published web assets corresponding to the versions in the HBase POM.
#!RemoteAsset:  sha256:38cee936dbd80138de6775683149f22e9226fc2d654392337a921f53000c789e
Source2:        https://registry.npmjs.org/bootstrap/-/bootstrap-5.3.3.tgz
#!RemoteAsset:  sha256:68a9f787516da47c680e09c187bcbac4536b6f85d90eb882844e12919e583f53
Source3:        https://registry.npmjs.org/jquery/-/jquery-3.7.1.tgz
#!RemoteAsset:  sha256:7912803370541218cfc9a27d9715c929a1b5dc524635b92e1ff5143b6ee3e2d1
Source4:        https://registry.npmjs.org/tablesorter/-/tablesorter-2.32.0.tgz
#!RemoteAsset:  sha256:b40db48b6aac0ae9c08d77ac1a540a8d70b820136395798c088f07770e9457a1
Source5:        https://registry.npmjs.org/vega/-/vega-5.32.0.tgz
#!RemoteAsset:  sha256:ecf1ee709c2bac9e0a4ead6908114b05b62c71493e10a8a4308109bb070f8eb1
Source6:        https://registry.npmjs.org/vega-embed/-/vega-embed-6.29.0.tgz
#!RemoteAsset:  sha256:e4cbfdd8f6f1abe381c59cd558fd6a559c12b1496bfdf2e0c3295263a40fe4da
Source7:        https://registry.npmjs.org/vega-lite/-/vega-lite-5.23.0.tgz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -G
BuildOption(build):  assembly:single
BuildOption(build):  --
BuildOption(build):  -Dos.detected.classifier=linux-%{_arch}
# The assembly needs test classifiers for integration and load-test commands.
BuildOption(build):  -DskipTests

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.aayushatharva.brotli4j:brotli4j)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.lmax:disruptor) >= 4
BuildRequires:  mvn(com.sun.activation:javax.activation)
BuildRequires:  mvn(com.sun.xml.ws:jaxws-rt)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-validator:commons-validator)
BuildRequires:  mvn(dnsjava:dnsjava)
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.2.6)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.opentelemetry.javaagent:opentelemetry-javaagent)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-bom:pom:)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-testing)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(javax.xml.ws:jaxws-api)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.spy:spymemcached)
BuildRequires:  mvn(org.agrona:agrona)
BuildRequires:  mvn(org.apache.avro:avro:1.11.5)
BuildRequires:  mvn(org.apache.commons:commons-crypto)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.curator:curator-client)
BuildRequires:  mvn(org.apache.curator:curator-framework)
BuildRequires:  mvn(org.apache.curator:curator-recipes)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations)
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-app::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-jobclient::tests:)
BuildRequires:  mvn(org.apache.hadoop:hadoop-minicluster)
BuildRequires:  mvn(org.apache.hadoop:hadoop-minikdc)
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-tests::tests:)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-gson)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jackson-jaxrs-json-provider)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jersey)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jetty-12-plus-core)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jetty-12-plus-ee8)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-miscellaneous)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-netty)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-netty-tcnative)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-protobuf)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-thrift)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-unsafe)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-archetype-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper:9)
BuildRequires:  mvn(org.apache.yetus:audience-annotations)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.awaitility:awaitility)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:xml-maven-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(org.jruby:jruby-complete)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.13.4)
BuildRequires:  mvn(org.mockito:mockito-bom:pom:)
BuildRequires:  mvn(org.mockito:mockito-core) >= 5
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.skyscreamer:jsonassert)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:jul-to-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)
BuildRequires:  mvn(tools.profiler:async-profiler)

Requires:       hostname
Requires:       java-headless
Requires:       mvn(io.opentelemetry:opentelemetry-common)
Requires:       mvn(dnsjava:dnsjava)
Requires:       mvn(jakarta.el:jakarta.el-api:3)

%patchlist
# Use Java buffer access when Netty cannot obtain a direct buffer address.
2002-hbase-netty-direct-buffers.patch
# Initialize Jasper before Jetty loads the precompiled JSP pages.
2003-hbase-initialize-jasper.patch
# Check individual WAL slots through the Disruptor 4 API.
2004-check-published-wal-events-with-disruptor-4.patch
# Keep the HBase trace schema and locate the current semconv JAR for MapReduce.
2005-preserve-hbase-trace-keys.patch

%description
Apache HBase provides random, real-time read and write access to large
datasets. It supports a standalone mode as well as distributed operation
on the Hadoop Distributed File System.

%package        shaded-client
Summary:        Shaded Apache HBase Java client libraries

%description    shaded-client
The Apache HBase client and the client built for applications that supply
their own Hadoop libraries.

%prep
%autosetup -p1 -n hbase-%{version}

# zkcli uses the same reader and terminal as the system ZooKeeper.
# Keep them in lib/zkcli so the JRuby shell can continue using JLine 2.
for module in hbase-assembly hbase-assembly-byo-hadoop hbase-dev-generate-classpath; do
    %pom_xpath_remove "pom:dependency[pom:groupId='org.jline' and pom:artifactId='jline']/pom:classifier" "$module"
    %pom_change_dep org.jline:jline :jline-reader:any "$module"
    %pom_add_dep org.jline:jline-terminal:any "$module"
done
sed -i 's|>org.jline:jline<|>org.jline:*<|g' \
    hbase-assembly/src/main/assembly/{client,hadoop-three-compat}.xml \
    hbase-assembly-byo-hadoop/src/main/assembly/hadoop-three-compat.xml

# Mockito 5 enables the inline mock maker in mockito-core. The other
# three modules already declare mockito-core as a test dependency.
%pom_change_dep org.mockito:mockito-inline :mockito-core hbase-server
%pom_remove_dep org.mockito:mockito-inline hbase-{asyncfs,client,common}

# Build the fixtures needed by the integration tools without starting an
# embedded directory server for the excluded HTTP authentication tests.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test' and starts-with(pom:groupId,'org.apache.directory.')]" hbase-http
%pom_add_plugin :maven-compiler-plugin hbase-http '
  <configuration>
    <testExcludes>
      <testExclude>**/http/TestLdapHttpServer.java</testExclude>
      <testExclude>**/http/LdapServerTestBase.java</testExclude>
      <testExclude>**/http/TestLdapAdminACL.java</testExclude>
    </testExcludes>
  </configuration>'

# The info server uses Jetty 9 and the javax.servlet JSP API.
%pom_xpath_set 'pom:properties/pom:tomcat.jasper.version' 9

hadoop_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.apache.hadoop:hadoop-common)')"
%pom_xpath_set 'pom:properties/pom:hadoop-three.version' "$hadoop_version"

# The assembly names the agent by version and the launcher searches lib/trace.
agent_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(io.opentelemetry.javaagent:opentelemetry-javaagent)')"
%pom_xpath_set 'pom:properties/pom:opentelemetry-javaagent.version' "$agent_version"

# The RPM build runs the upstream code generators and binary assembly.
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :spotbugs-maven-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :warbucks-maven-plugin
# The upstream timestamp goal supplies the copyright year for NOTICE files.
%pom_remove_plugin :buildnumber-maven-plugin
year=$(date -u -r NOTICE.txt +%%Y)
%pom_xpath_inject pom:project/pom:properties "<build.year>$year</build.year>"

# SpotBugs provides the edu.umd.cs.findbugs.annotations API.
%pom_change_dep -r com.github.stephenc.findbugs:findbugs-annotations com.github.spotbugs:spotbugs-annotations:any

# Supply the same UI assets that the upstream build extracts from WebJars.
%pom_xpath_remove "pom:execution[starts-with(pom:id,'unpack-ui-resources-')]" hbase-server
static=hbase-server/src/main/resources/hbase-webapps/static
mkdir -p "$static"/{js,css}
tar -xOf %{SOURCE2} package/dist/js/bootstrap.bundle.min.js > "$static/js/bootstrap.bundle.min.js"
tar -xOf %{SOURCE2} package/dist/css/bootstrap.min.css > "$static/css/bootstrap.min.css"
tar -xOf %{SOURCE3} package/dist/jquery.min.js > "$static/js/jquery.min.js"
tar -xOf %{SOURCE4} package/dist/js/jquery.tablesorter.min.js > "$static/js/jquery.tablesorter.min.js"
tar -xOf %{SOURCE4} package/dist/js/parsers/parser-date-iso8601.min.js > "$static/js/parser-date-iso8601.min.js"
tar -xOf %{SOURCE5} package/build/vega.min.js > "$static/js/vega.min.js"
tar -xOf %{SOURCE6} package/build/vega-embed.min.js > "$static/js/vega-embed.min.js"
tar -xOf %{SOURCE7} package/build/vega-lite.min.js > "$static/js/vega-lite.min.js"

mkdir web-licenses
tar -xOf %{SOURCE2} package/LICENSE > web-licenses/bootstrap
tar -xOf %{SOURCE3} package/LICENSE.txt > web-licenses/jquery
tar -xOf %{SOURCE4} package/README.md > web-licenses/tablesorter
tar -xOf %{SOURCE5} package/LICENSE > web-licenses/vega
tar -xOf %{SOURCE6} package/LICENSE > web-licenses/vega-embed
tar -xOf %{SOURCE7} package/LICENSE > web-licenses/vega-lite

# All three code generators use the shaded protocol in HBase 3.
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']"
%pom_xpath_replace "pom:plugin[pom:artifactId='protobuf-maven-plugin']//pom:protocArtifact" \
    '<protocExecutable>%{_bindir}/protoc</protocExecutable>' hbase-protocol-shaded hbase-examples hbase-rest

# Keep Jersey 2, JCTools and the XML libraries private in the shaded clients.
# As with the other relocations, the shade plugin also rewrites service names.
for package in com.sun.activation com.sun.msv com.sun.research.ws \
               javax.activation javax.inject javax.servlet.jsp javax.xml.bind \
               jersey.repackaged jp.gr.xml org.glassfish.hk2 org.glassfish.jersey \
               org.iso_relax org.jctools org.jvnet.hk2 org.relaxng; do
    %pom_xpath_inject "pom:configuration/pom:relocations" "
      <relocation>
        <pattern>$package</pattern>
        <shadedPattern>\${shaded.prefix}.$package</shadedPattern>
      </relocation>" hbase-shaded
done

# Shade rewrites the DNS provider name but not its multi-release class path.
# Use the system dnsjava provider on JDK 18+ and keep the shaded DNS API.
%pom_xpath_inject "pom:filter[pom:artifact='dnsjava:dnsjava']/pom:excludes" \
    '<exclude>META-INF/services/java.net.spi.InetAddressResolverProvider</exclude>
     <exclude>META-INF/versions/*/org/xbill/DNS/**</exclude>' hbase-shaded

# The shaded client integration tests use exec:exec. Honor skipTests there
# while keeping the upstream validation of the two test scripts.
%pom_xpath_inject "pom:execution[pom:phase='integration-test' and starts-with(pom:id, 'check-jar-contents')]/pom:configuration" \
    '<skip>${skipTests}</skip>' hbase-shaded/hbase-shaded-{,with-hadoop-}check-invariants

# The distribution explicitly includes hbase-annotations, whose classes
# are in its tests classifier, and hbase-openssl, whose POM pulls in the
# shaded tcnative runtime. Keep the primary artifacts for the assembly.
%pom_add_plugin :maven-jar-plugin hbase-annotations hbase-extensions/hbase-openssl '
  <executions>
    <execution>
      <id>default-jar</id>
      <configuration><skipIfEmpty>false</skipIfEmpty></configuration>
    </execution>
  </executions>'

# Antrun 3 runs the Ant tasks inside a target. The archetype plugin also
# starts a second Maven process and passes it the current settings file.
archetypes=hbase-archetypes/hbase-archetype-builder
sed -i '/<artifactId>maven-antrun-plugin<\/artifactId>/,/<\/plugin>/ {
    s|<configuration>|<configuration><target>|
    s|</configuration>|</target></configuration>|
}' "$archetypes/pom.xml"
cat > "$archetypes/offline-settings.xml" <<'EOF'
<settings xmlns="http://maven.apache.org/SETTINGS/1.0.0">
  <offline>true</offline>
</settings>
EOF
sed -i 's|^mvn archetype:|xmvn -o -B -s "$workingDir/offline-settings.xml" org.apache.maven.plugins:maven-archetype-plugin:SYSTEM:|' "$archetypes/createArchetypes.sh"

%build -p
export JAVA_HOME=%{java_home}
%mvn_package 'org.apache.hbase:*:jar:tests:' __default
%mvn_package :hbase-shaded-client shaded-client
%mvn_package :hbase-shaded-client-byo-hadoop shaded-client

%build -a
# The builder invokes Maven separately for both generated archetypes.
for project in hbase-client-project hbase-shaded-client-project; do
    dir="hbase-archetypes/$project/target/build-archetype/target/generated-sources/archetype"
    %mvn_artifact "$dir/pom.xml" "$dir/target/$project-archetype-%{version}.jar"
done

%install -a
install -d target/hbase-distribution %{buildroot}%{hbase_home} \
    %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{_bindir}
tar -xf hbase-assembly/target/hbase-%{version}-bin.tar.gz --strip-components=1 -C target/hbase-distribution
# Since HBASE-28921 the server JAR excludes the web applications.
# The launcher loads them from the root of the binary distribution.
cp -a target/hbase-distribution/{bin,lib,hbase-webapps} %{buildroot}%{hbase_home}/
cp -a target/hbase-distribution/conf/. %{buildroot}%{_sysconfdir}/hbase/
ln -rs %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{hbase_home}/conf
find %{buildroot}%{hbase_home} %{buildroot}%{_sysconfdir}/hbase \
    -type f -name '*.cmd' -delete
chmod 0644 LICENSE.txt NOTICE.txt
hbase_bin=%{buildroot}%{hbase_home}/bin
sed -i '1s|^#![[:space:]]*/usr/bin/env bash$|#!/bin/bash|' "$hbase_bin"/{hbase,*.sh}
# The daemon scripts source these files. JRuby and JShell read the other inputs.
sed -i -e '1{/^#!/d;}' -e 's|^# export JAVA_HOME=.*|export JAVA_HOME="${JAVA_HOME:-%{java_home}}"|' \
    -e 's|^# export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP=.*|export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP="${HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP:-true}"|' \
    %{buildroot}%{_sysconfdir}/hbase/hbase-env.sh
chmod 0644 "$hbase_bin"/{hbase-common.sh,hbase-config.sh,hbase_startup.jsh}
find "$hbase_bin" -name '*.rb' ! -name get-active-master.rb -exec chmod 0644 {} +
sed -i '1c#!%{hbase_home}/bin/hbase-jruby' "$hbase_bin/get-active-master.rb"

%mvn_subst %{buildroot}%{hbase_home}/lib
# The assembly can pin an older context POM while the system library
# loads ComponentLoader from the new common artifact.
lib=%{buildroot}%{hbase_home}/lib
if ! compgen -G "$lib/opentelemetry-common*.jar" >/dev/null; then
    ln -s "$(find-jar io.opentelemetry:opentelemetry-common)" "$lib/"
fi
# The shaded JAR also contains Jetty's own Maven metadata. XMvn may
# select jetty-server, which does not contain HBase's relocated classes.
jetty_core=$(find-jar org.apache.hbase.thirdparty:hbase-shaded-jetty-12-plus-core)
for jar in %{buildroot}%{hbase_home}/lib/hbase-shaded-jetty-12-plus-core-*.jar; do
    test -L "$jar"
    ln -sfn "$jetty_core" "$jar"
done
# Preserve the classifier on HBase's packaged integration and load-test tools.
find %{buildroot}%{hbase_home}/lib -name 'hbase-*-%{version}-tests.jar' | while read -r jar; do
    module=$(basename "$jar" '-%{version}-tests.jar')
    fixture=%{buildroot}%{_javadir}/%{name}/$module-tests.jar
    test -f "$fixture"
    ln -srf "$fixture" "$jar"
done
# The shaded launcher only loads external libraries from this subdirectory.
ln -s "$(find-jar dnsjava:dnsjava)" %{buildroot}%{hbase_home}/lib/client-facing-thirdparty/dnsjava.jar
# Jasper uses javax.el. The unversioned Jakarta EL JAR exports jakarta.el.
ln -sfn %{_javadir}/jakarta-el/jakarta.el-api-3.jar %{buildroot}%{hbase_home}/lib/jakarta.el-api-3.jar
find %{buildroot}%{hbase_home}/lib -type l -name '*.jar' | while read -r jar; do
    target=$(readlink "$jar")
    case "$target" in
        %{_prefix}/*) ln -srf "%{buildroot}$target" "$jar" ;;
    esac
done

sed -e 's|@JAVA_HOME@|%{java_home}|g' -e 's|@HBASE_HOME@|%{hbase_home}|g' \
    %{SOURCE1} > hbase-launcher
install -m 0755 hbase-launcher %{buildroot}%{_bindir}/hbase

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt web-licenses/
%config(noreplace) %{_sysconfdir}/hbase/
%{_bindir}/hbase
%{hbase_home}/

%files shaded-client -f .mfiles-shaded-client
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
