# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tez
Version:        0.10.5
Release:        %autorelease
Summary:        Apache Tez execution engine libraries for Hive
License:        Apache-2.0
URL:            https://tez.apache.org/
VCS:            git:https://github.com/apache/tez.git
#!RemoteAsset:  sha256:d2e215b1c60d243dbaa589113dcab8631120e0d8d27f830a84f6952a8f672570
Source0:        https://archive.apache.org/dist/tez/%{version}/apache-tez-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  protobuf25-compiler
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(com.google.code.findbugs:jsr305) = 3.0.2
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap) = 1.3.0
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(org.codehaus.jettison:jettison) = 1.5.4
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.apache.hadoop:hadoop-annotations) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-auth) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-common) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-common) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-api) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-client) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-common) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-yarn-server-web-proxy) = 3.5.0
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(org.apache.commons:commons-collections4)

%description
Apache Tez is a YARN execution engine used by Hive. This bootstrap build
contains the core API, runtime, DAG, MapReduce compatibility, and protobuf
history modules needed to compile HiveServer2.

The legacy timeline REST client and optional asynchronous Netty shuffle client
are disabled. Tez user-payload compression uses the Java zlib implementation
in this bootstrap package rather than xerial-snappy; all runtime components
must therefore come from the same package build.

%prep
%autosetup -n apache-tez-%{version}-src

%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :findbugs-maven-plugin
%pom_remove_plugin -r :dependency-check-maven
%pom_remove_plugin -r :maven-gpg-plugin
%pom_remove_plugin -r :buildnumber-maven-plugin
%pom_remove_plugin -r :build-helper-maven-plugin
%pom_remove_plugin -r :protoc-jar-maven-plugin
%pom_remove_plugin com.github.os72:protoc-jar-maven-plugin tez-plugins/tez-protobuf-history-plugin/pom.xml
%pom_remove_dep junit:junit hadoop-shim-impls/hadoop-shim-2.8/pom.xml
%pom_remove_plugin -r :maven-antrun-plugin
python3 - <<'PYTEZREMOTE'
p = 'pom.xml'
s = open(p).read()
plugin = '\n        <plugin>\n          <groupId>org.apache.maven.plugins</groupId>\n          <artifactId>maven-remote-resources-plugin</artifactId>\n          <version>3.1.0</version>\n          <configuration>\n            <skip>true</skip>\n          </configuration>\n        </plugin>'
marker = s.find('<build>')
plugins = s.find('<plugins>', marker)
if plugins < 0:
    raise SystemExit('root plugins element not found')
s = s[:plugins + len('<plugins>')] + plugin + s[plugins + len('<plugins>'):]
open(p, 'w').write(s)
PYTEZREMOTE

# Align versions with artifacts built in this repository.
python3 - <<'PY'
import pathlib, re
root = pathlib.Path('pom.xml')
s = root.read_text()
repl = {
    '<guava.version>32.0.1-jre</guava.version>': '<guava.version>33.4.8-jre</guava.version>',
    '<hadoop.version>3.4.1</hadoop.version>': '<hadoop.version>3.5.0</hadoop.version>',
    '<jsr305.version>3.0.0</jsr305.version>': '<jsr305.version>3.0.2</jsr305.version>',
    '<netty.version>4.1.116.Final</netty.version>': '<netty.version>4.2.7.Final</netty.version>',
    '<roaringbitmap.version>1.2.1</roaringbitmap.version>': '<roaringbitmap.version>1.3.0</roaringbitmap.version>',
    '<servlet-api.version>3.1.0</servlet-api.version>': '<servlet-api.version>4.0.1</servlet-api.version>',
    '<slf4j.version>1.7.36</slf4j.version>': '<slf4j.version>2.0.17</slf4j.version>',
    '<maven-shade-plugin.version>3.6.0</maven-shade-plugin.version>': '<maven-shade-plugin.version>3.6.2</maven-shade-plugin.version>',
}
for old, new in repl.items():
    if old not in s:
        raise SystemExit('missing property: ' + old)
    s = s.replace(old, new)
root.write_text(s)
PY

# Remove the optional async HTTP SSL configuration path. The bootstrap build
# uses synchronous JDK HTTP connections only.
python3 - <<'PYTEZSSLASYNC'
import re
p = 'tez-runtime-library/src/main/java/org/apache/tez/http/SSLFactory.java'
s = open(p).read()
for line in [
    'import org.asynchttpclient.DefaultAsyncHttpClientConfig;\n',
    'import io.netty.handler.ssl.ClientAuth;\n',
    'import io.netty.handler.ssl.JdkSslContext;\n',
    'import io.netty.handler.ssl.SupportedCipherSuiteFilter;\n',
]:
    s = s.replace(line, '')
s2 = re.sub(r'(?ms)\n  /\*\*\n   \* Set ssl context for.*?\n  \}\n\}', '\n}', s)
if s2 == s or 'DefaultAsyncHttpClientConfig' in s2:
    raise SystemExit('async SSL configure method not removed')
open(p, 'w').write(s2)
PYTEZSSLASYNC

# Remove optional legacy timeline REST support. It depends on Jersey 1.x and is
# not needed by the Hive compile-time/runtime bootstrap path.
rm -f tez-api/src/main/java/org/apache/tez/dag/api/client/DAGClientTimelineImpl.java \
      tez-api/src/main/java/org/apache/tez/dag/api/client/TimelineReaderFactory.java
python3 - <<'PY'
p = 'tez-api/src/main/java/org/apache/tez/dag/api/client/DAGClientImpl.java'
s = open(p).read()
s = s.replace('''isATSEnabled = conf.get(TezConfiguration.TEZ_HISTORY_LOGGING_SERVICE_CLASS, "")
        .equals("org.apache.tez.dag.history.logging.ats.ATSHistoryLoggingService") &&
        conf.getBoolean(TezConfiguration.TEZ_DAG_HISTORY_LOGGING_ENABLED,
            TezConfiguration.TEZ_DAG_HISTORY_LOGGING_ENABLED_DEFAULT) &&
        conf.getBoolean(TezConfiguration.TEZ_AM_HISTORY_LOGGING_ENABLED,
            TezConfiguration.TEZ_AM_HISTORY_LOGGING_ENABLED_DEFAULT) &&
        DAGClientTimelineImpl.isSupported();''', 'isATSEnabled = false;')
s = s.replace('''realClient.close();
    realClient = new DAGClientTimelineImpl(appId, dagId, conf, frameworkClient,
        (int) (2 * PRINT_STATUS_INTERVAL_MILLIS));
    LOG.debug("dag completed switching to DAGClientTimelineImpl");''', 'throw new TezException("Timeline client support is not available in this build");')
if 'DAGClientTimelineImpl' in s:
    raise SystemExit('timeline references remain')
open(p, 'w').write(s)
PY

# Use the synchronous JDK shuffle HTTP implementation. The optional async
# implementation requires the large async-http-client/reactive-streams chain.
rm -rf tez-runtime-library/src/main/java/org/apache/tez/http/async
python3 - <<'PY'
p = 'tez-runtime-library/src/main/java/org/apache/tez/runtime/library/common/TezRuntimeUtils.java'
s = open(p).read()
s = s.replace('import org.apache.tez.http.async.netty.AsyncHttpConnection;\n', '')
s = s.replace('''    if (asyncHttp) {
      //TODO: support other async packages? httpclient-async?
      return new AsyncHttpConnection(url, params, logIdentifier, jobTokenSecretManager);
    } else {
      return new HttpConnection(url, params, logIdentifier, jobTokenSecretManager);
    }''', '''    return new HttpConnection(url, params, logIdentifier, jobTokenSecretManager);''')
if 'AsyncHttpConnection' in s:
    raise SystemExit('async HTTP references remain')
open(p, 'w').write(s)
PY

# Avoid a native xerial-snappy dependency in this bootstrap. Both the writer
# and reader are inside Tez, so using zlib keeps the payload internally
# consistent for a homogeneous installation.
python3 - <<'PY'
p = 'tez-api/src/main/java/org/apache/tez/common/TezUtils.java'
s = open(p).read()
s = s.replace('import org.xerial.snappy.SnappyInputStream;\nimport org.xerial.snappy.SnappyOutputStream;\n', 'import java.util.zip.DeflaterOutputStream;\nimport java.util.zip.InflaterInputStream;\n')
s = s.replace('SnappyOutputStream', 'DeflaterOutputStream')
s = s.replace('SnappyInputStream', 'InflaterInputStream')
if 'org.xerial.snappy' in s or 'Snappy' in s:
    raise SystemExit('snappy references remain')
open(p, 'w').write(s)
PY

%pom_remove_dep -r com.sun.jersey:jersey-client
%pom_remove_dep -r com.sun.jersey:jersey-json
%pom_remove_dep -r org.asynchttpclient:async-http-client
%pom_remove_dep -r org.slf4j:slf4j-reload4j
%pom_remove_dep -r org.xerial.snappy:snappy-java
%pom_remove_dep -r junit:junit

# Generate protocol buffers with the system protobuf 3.25 compiler. The output
# is placed in the normal source tree, so neither protoc-jar nor build-helper
# is required.
proto_includes=
for include_dir in $(find . -type d -path '*/src/main/proto'); do
    proto_includes="$proto_includes -I$include_dir"
done
find . -type d -path '*/src/main/proto' | while read -r proto_dir; do
    java_dir=${proto_dir/src\/main\/proto/src\/main\/java}
    mkdir -p "$java_dir"
    %{_libexecdir}/protobuf25/protoc $proto_includes -I"$proto_dir" --java_out="$java_dir" "$proto_dir"/*.proto
done

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -- -DskipTests -Dcheckstyle.skip=true -Drat.skip=true -pl :hadoop-shim,:hadoop-shim-2.8,:tez-api,:tez-common,:tez-runtime-internals,:tez-runtime-library,:tez-mapreduce,:tez-dag,:tez-protobuf-history-plugin -am

%install
%mvn_install

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
