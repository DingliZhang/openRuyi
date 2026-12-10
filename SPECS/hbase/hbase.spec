# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hbase_home   %{_libexecdir}/hbase
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           hbase
Version:        2.6.7
Release:        %autorelease
Summary:        Distributed column-family data store
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase.git
#!RemoteAsset:  sha256:c452b472439cc254925e42876b510d942af2fdcbf925c70eec9e1506d2c77374
Source0:        https://downloads.apache.org/hbase/%{version}/hbase-%{version}-src.tar.gz

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf34-compiler
BuildRequires:  protobuf2-compiler
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl) = 2.24.3
BuildRequires:  mvn(org.slf4j:jul-to-slf4j) = 2.0.17
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer) = 1.5.3
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin) = 0.6.1
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.commons:commons-crypto) = 1.1.0
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations) = 4.9.3
BuildRequires:  mvn(org.apache.avro:avro:1.11.4)
BuildRequires:  mvn(org.agrona:agrona) = 1.22.0
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api) = 1.29.0
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-gson)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-miscellaneous)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-unsafe)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-netty)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-protobuf)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin) = 3.1.0
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine) = 3.3.1
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jmx)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin) = 3.0.0
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 1.3.5
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jersey)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jetty)

Requires:       java-25-openjdk-headless

%description
Apache HBase provides random, real-time read and write access to large
datasets. It supports a standalone mode as well as distributed operation
on the Hadoop Distributed File System.

%prep
%autosetup -n hbase-%{version}
mkdir -p hbase-assembly/target/maven-shared-archive-resources/META-INF
cp LICENSE.txt hbase-assembly/target/maven-shared-archive-resources/META-INF/LICENSE
cp NOTICE.txt hbase-assembly/target/maven-shared-archive-resources/META-INF/NOTICE
cp NOTICE.txt hbase-assembly/target/NOTICE.aggregate
%pom_remove_plugin org.apache.maven.plugins:maven-dependency-plugin hbase-server/pom.xml
python3 - <<'PYHBASEAGRONA'
p = 'hbase-server/pom.xml'
s = open(p).read()
old = '<artifactId>agrona</artifactId>\n      <version>1.12.0</version>'
new = '<artifactId>agrona</artifactId>\n      <version>1.22.0</version>'
if old not in s:
    raise SystemExit('agrona version not found')
open(p, 'w').write(s.replace(old, new, 1))
PYHBASEAGRONA
python3 - <<'PYHBASED4PROTOBUF'
# Adapt HBase to Disruptor 4 and protobuf 4 while preserving behavior. The
# direct-buffer RPC path now copies once instead of using the removed protobuf
# ByteInput internal API; the array-backed fast path is unchanged.
p = 'hbase-server/src/main/java/org/apache/hadoop/hbase/ipc/ServerRpcConnection.java'
s = open(p).read()
s = s.replace('import org.apache.hbase.thirdparty.com.google.protobuf.ByteInput;\n', '')
old = 'cis = UnsafeByteOperations.unsafeWrap(new ByteBuffByteInput(buf, buf.limit()), 0, buf.limit())\n        .newCodedInput();'
new = 'byte[] bytes = new byte[buf.limit()];\n      buf.get(0, bytes, 0, bytes.length);\n      cis = UnsafeByteOperations.unsafeWrap(bytes, 0, bytes.length).newCodedInput();'
if old not in s:
    raise SystemExit('ByteInput call site not found')
s = s.replace(old, new, 1)
start = s.find('  private static class ByteBuffByteInput extends ByteInput {')
if start < 0:
    raise SystemExit('ByteInput class not found')
inner_end = s.find('\n  }\n', start)
if inner_end < 0:
    raise SystemExit('ByteInput class end not found')
s = s[:start] + s[inner_end + len('\n  }\n'):]
open(p, 'w').write(s)

p = 'hbase-server/src/main/java/org/apache/hadoop/hbase/regionserver/wal/FSHLog.java'
s = open(p).read()
s = s.replace('import com.lmax.disruptor.LifecycleAware;\n', '')
s = s.replace('implements EventHandler<RingBufferTruck>, LifecycleAware', 'implements EventHandler<RingBufferTruck>')
if 'LifecycleAware' in s:
    raise SystemExit('LifecycleAware references remain')
open(p, 'w').write(s)

p = 'hbase-server/src/main/java/org/apache/hadoop/hbase/regionserver/wal/AsyncFSWAL.java'
s = open(p).read()
s = s.replace('.isPublished(', '.isAvailable(')
open(p, 'w').write(s)
PYHBASED4PROTOBUF
%pom_disable_module hbase-shell
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r com.github.spotbugs:spotbugs-maven-plugin
%pom_remove_plugin -r org.apache.rat:apache-rat-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-checkstyle-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-javadoc-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-source-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-site-plugin
%pom_remove_plugin -r org.jacoco:jacoco-maven-plugin
%pom_remove_plugin -r org.codehaus.mojo:buildnumber-maven-plugin
%pom_remove_plugin -r com.diffplug.spotless:spotless-maven-plugin
%pom_remove_plugin -r org.codehaus.mojo:flatten-maven-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-enforcer-plugin
%pom_remove_plugin -r net.revelc.code:warbucks-maven-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-remote-resources-plugin
%pom_remove_plugin org.codehaus.mojo:exec-maven-plugin hbase-thrift/pom.xml
%pom_remove_plugin org.codehaus.mojo:exec-maven-plugin hbase-assembly/pom.xml
%pom_remove_dep org.apache.tomcat:tomcat-jasper hbase-server/pom.xml
%pom_remove_dep javax.servlet.jsp:javax.servlet.jsp-api hbase-server/pom.xml
python3 - <<'PYHBASEREMOTE'
p = 'pom.xml'
s = open(p).read()
plugin = '\n        <plugin>\n          <groupId>org.apache.maven.plugins</groupId>\n          <artifactId>maven-remote-resources-plugin</artifactId>\n          <configuration>\n            <skip>true</skip>\n          </configuration>\n        </plugin>'
if '<artifactId>maven-remote-resources-plugin</artifactId>\n          <configuration>\n            <skip>true</skip>' not in s:
    marker = s.find('<build>')
    plugins = s.find('<plugins>', marker)
    s = s[:plugins + len('<plugins>')] + plugin + s[plugins + len('<plugins>'):]
open(p, 'w').write(s)
PYHBASEREMOTE
sed -i -e 's|<maven.antrun.version>1.8</maven.antrun.version>|<maven.antrun.version>3.1.0</maven.antrun.version>|' \
    -e 's|<license.bundles.dependencies>true</license.bundles.dependencies>|\0\n    <build.year>2026</build.year>|' pom.xml
grep -q '<build.year>' pom.xml || sed -i 's|</properties>|    <build.year>2026</build.year>\n  </properties>|' pom.xml
%pom_remove_dep org.apache.hbase:hbase-shell hbase-assembly/pom.xml
%pom_remove_dep org.hamcrest:hamcrest hbase-assembly/pom.xml
%pom_remove_dep org.junit.jupiter:junit-jupiter-api hbase-assembly/pom.xml
%pom_remove_dep org.junit.jupiter:junit-jupiter-engine hbase-assembly/pom.xml
%pom_remove_dep org.junit.jupiter:junit-jupiter-params hbase-assembly/pom.xml
%pom_remove_dep org.junit.platform:junit-platform-launcher hbase-assembly/pom.xml
%pom_remove_dep org.mockito:mockito-core hbase-assembly/pom.xml
%pom_remove_dep -r javax.activation:javax.activation-api
%pom_remove_dep -r org.xerial.snappy:snappy-java
python3 - <<'PYHBASEJSP'
p = 'hbase-server/pom.xml'
lines = open(p).readlines()
lines = [line for line in lines if '<taskdef classname="org.apache.jasper.JspC"' not in line and '<jspcompiler ' not in line]
open(p, 'w').writelines(lines)
PYHBASEJSP
python3 - <<'PYHBASEACTIVATION'
import re
p = 'hbase-hadoop2-compat/pom.xml'
s = open(p).read()
s = re.sub(r'(?ms)^\s*<dependency>\s*<!--(?:(?!</dependency>).)*?<artifactId>javax\.activation-api</artifactId>.*?^\s*</dependency>\n', '', s)
s = re.sub(r'(?ms)^\s*<dependency>\s*<groupId>javax\.activation</groupId>\s*<artifactId>javax\.activation-api</artifactId>.*?^\s*</dependency>\n', '', s)
open(p, 'w').write(s)
PYHBASEACTIVATION
python3 - <<'PYHBASEWEBAPIS'
import pathlib
p = pathlib.Path('pom.xml')
s = p.read_text()
s = s.replace('<servlet.api.version>3.1.0</servlet.api.version>', '<servlet.api.version>4.0.1</servlet.api.version>')
s = s.replace('<wx.rs.api.version>2.1.1</wx.rs.api.version>', '<wx.rs.api.version>2.1.6</wx.rs.api.version>')
s = s.replace('<jaxb-api.version>2.3.1</jaxb-api.version>', '<jaxb-api.version>2.3.3</jaxb-api.version>')
s = s.replace('<groupId>javax.ws.rs</groupId>\n        <artifactId>javax.ws.rs-api</artifactId>', '<groupId>jakarta.ws.rs</groupId>\n        <artifactId>jakarta.ws.rs-api</artifactId>')
s = s.replace('<groupId>javax.xml.bind</groupId>\n        <artifactId>jaxb-api</artifactId>', '<groupId>jakarta.xml.bind</groupId>\n        <artifactId>jakarta.xml.bind-api</artifactId>')
s = s.replace('<groupId>javax.annotation</groupId>\n        <artifactId>javax.annotation-api</artifactId>\n        <version>1.2</version>', '<groupId>jakarta.annotation</groupId>\n        <artifactId>jakarta.annotation-api</artifactId>\n        <version>1.3.5</version>')
p.write_text(s)
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    s2 = s.replace('<groupId>javax.ws.rs</groupId>', '<groupId>jakarta.ws.rs</groupId>')
    s2 = s2.replace('<artifactId>javax.ws.rs-api</artifactId>', '<artifactId>jakarta.ws.rs-api</artifactId>')
    s2 = s2.replace('<groupId>javax.xml.bind</groupId>', '<groupId>jakarta.xml.bind</groupId>')
    s2 = s2.replace('<artifactId>jaxb-api</artifactId>', '<artifactId>jakarta.xml.bind-api</artifactId>')
    if s2 != s:
        path.write_text(s2)
PYHBASEWEBAPIS
python3 - <<'PYHBASEERRORPRONE'
p = 'pom.xml'
s = open(p).read()
dep = '      <dependency>\n        <groupId>com.google.errorprone</groupId>\n        <artifactId>error_prone_annotations</artifactId>\n        <version>2.36.0</version>\n      </dependency>\n'
if 'error_prone_annotations' not in s:
    s = s.replace('  </dependencyManagement>\n', '  </dependencyManagement>\n  <dependencies>\n' + dep + '  </dependencies>\n', 1)
open(p, 'w').write(s)
PYHBASEERRORPRONE
python3 - <<'PYHBASEMODEL'
import re
p = 'pom.xml'
s = open(p).read()
s = re.sub(r'(?ms)^\s*<extensions>\s*<extension>.*?</extensions>\n', '', s, count=1)
for artifact in ('junit-bom', 'mockito-bom', 'opentelemetry-bom', 'netty-bom'):
    s = re.sub(r'(?ms)^\s*<dependency>\s*<groupId>[^<]+</groupId>\s*<artifactId>' + artifact + r'</artifactId>.*?^\s*</dependency>\n', '', s)
open(p, 'w').write(s)
PYHBASEMODEL
python3 - <<'PYHBASEPROTOC'
p = 'hbase-protocol-shaded/pom.xml'
s = open(p).read()
s = s.replace(
    '<protocArtifact>com.google.protobuf:protoc:${internal.protobuf.version}:exe:${os.detected.classifier}</protocArtifact>',
    '<protocExecutable>/usr/libexec/protobuf34/protoc</protocExecutable>')
open(p, 'w').write(s)
PYHBASEPROTOC
python3 - <<'PYHBASEPROTOC2'
p = 'pom.xml'
s = open(p).read()
s = s.replace(
    '<protocArtifact>${external.protobuf.groupid}:protoc:${external.protoc.version}:exe:${os.detected.classifier}</protocArtifact>',
    '<protocExecutable>/usr/libexec/protobuf2/protoc</protocExecutable>')
open(p, 'w').write(s)
PYHBASEPROTOC2
python3 - <<'PYHBASELOGGING'
import pathlib
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    s2 = s.replace('log4j-slf4j-impl', 'log4j-slf4j2-impl')
    if s2 != s:
        path.write_text(s2)
p = 'pom.xml'
s = open(p).read()
s = s.replace('<log4j2.version>2.25.4</log4j2.version>', '<log4j2.version>2.24.3</log4j2.version>')
s = s.replace('<slf4j.version>1.7.33</slf4j.version>', '<slf4j.version>2.0.17</slf4j.version>')
open(p, 'w').write(s)
PYHBASELOGGING
python3 - <<'PYHBASESMALLLIBS'
import pathlib
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    s2 = s.replace('<artifactId>findbugs-annotations</artifactId>', '<artifactId>spotbugs-annotations</artifactId>')
    s2 = s2.replace('<groupId>com.github.stephenc.findbugs</groupId>', '<groupId>com.github.spotbugs</groupId>')
    if s2 != s:
        path.write_text(s2)
p = 'pom.xml'
s = open(p).read()
s = s.replace('<avro.version>1.11.5</avro.version>', '<avro.version>1.11.4</avro.version>')
s = s.replace('<caffeine.version>2.8.1</caffeine.version>', '<caffeine.version>3.3.1</caffeine.version>')
s = s.replace('<findbugs-annotations.version>1.3.9-1</findbugs-annotations.version>', '<findbugs-annotations.version>4.9.3</findbugs-annotations.version>')
open(p, 'w').write(s)
PYHBASESMALLLIBS
python3 - <<'PYHBASEOTEL'
import pathlib, re
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>io\.opentelemetry\.javaagent</groupId>\s*<artifactId>opentelemetry-javaagent</artifactId>.*?</dependency>', '', s)
    def versioned(match):
        body = match.group(0)
        artifact = match.group(1)
        if '<version>' in body:
            return body
        version = '1.29.0-alpha' if artifact == 'opentelemetry-semconv' else '1.29.0'
        return body.replace('</artifactId>', '</artifactId>' + chr(10) + '      <version>' + version + '</version>', 1)
    s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>io\.opentelemetry(?:\.semconv)?</groupId>\s*<artifactId>(opentelemetry-(?:api|semconv))</artifactId>.*?</dependency>', versioned, s)
    path.write_text(s)
p = pathlib.Path('pom.xml')
s = p.read_text().replace('<opentelemetry.version>1.49.0</opentelemetry.version>', '<opentelemetry.version>1.29.0</opentelemetry.version>')
p.write_text(s)
PYHBASEOTEL
python3 - <<'PYHBASEOTELFIX'
import pathlib
for path in pathlib.Path('.').rglob('pom.xml'):
    lines = path.read_text().splitlines()
    out = []
    for i, line in enumerate(lines):
        out.append(line)
        if '<artifactId>opentelemetry-api</artifactId>' in line:
            following = '\n'.join(lines[i + 1:i + 4])
            if '<version>' not in following:
                out.append('      <version>1.29.0</version>')
        if '<artifactId>opentelemetry-semconv</artifactId>' in line:
            following = '\n'.join(lines[i + 1:i + 4])
            if '<version>' not in following:
                out.append('      <version>1.29.0.alpha</version>')
    path.write_text('\n'.join(out) + '\n')
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text().replace('1.29.0-alpha', '1.29.0.alpha')
    path.write_text(s)
PYHBASEOTELFIX

python3 - <<'PYHBASEZKDEP'
p = 'hbase-common/pom.xml'
s = open(p).read()
if '<artifactId>zookeeper</artifactId>' not in s:
    needle = '    <!-- tracing Dependencies -->\n'
    dep = '    <dependency>\n      <groupId>org.apache.zookeeper</groupId>\n      <artifactId>zookeeper</artifactId>\n    </dependency>\n'
    s = s.replace(needle, dep + needle, 1)
open(p, 'w').write(s)
PYHBASEZKDEP
python3 - <<'PYHBASEMETRICSJMX'
p = 'hbase-client/pom.xml'
s = open(p).read()
needle = '    <dependency>\n      <groupId>io.dropwizard.metrics</groupId>\n      <artifactId>metrics-core</artifactId>\n    </dependency>\n'
if 'metrics-jmx' not in s:
    extra = '    <dependency>\n      <groupId>io.dropwizard.metrics</groupId>\n      <artifactId>metrics-jmx</artifactId>\n      <version>4.2.37</version>\n    </dependency>\n'
    s = s.replace(needle, needle + extra, 1)
open(p, 'w').write(s)
p = 'hbase-client/src/main/java/org/apache/hadoop/hbase/client/MetricsConnection.java'
s = open(p).read().replace('import com.codahale.metrics.JmxReporter;', 'import com.codahale.metrics.jmx.JmxReporter;')
open(p, 'w').write(s)
PYHBASEMETRICSJMX
python3 - <<'PYHBASETESTDEPS'
import pathlib
import re
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    def drop(match):
        block = match.group(0)
        return '' if '<scope>test</scope>' in block or '<type>test-jar</type>' in block else block
    s2 = re.sub(r'(?ms)\s*<dependency>.*?</dependency>', drop, s)
    if s2 != s:
        path.write_text(s2)
PYHBASETESTDEPS

python3 - <<'PYHBASEASSEMBLYFILESETS'
import re
for p in ('hbase-assembly/src/main/assembly/components.xml', 'hbase-assembly/src/main/assembly/hadoop-two-compat.xml'):
    s = open(p).read()
    def drop(match):
        block = match.group(0)
        if re.search(r'\$\{[^}]*\.test\.jar\}', block):
            return ''
        if re.search(r'\.\./hbase-(it|rest|thrift|mapreduce)/', block):
            return ''
        return block
    s = re.sub(r'(?ms)^\s*<fileSet>.*?^\s*</fileSet>\n?', drop, s)
    open(p, 'w').write(s)
PYHBASEASSEMBLYFILESETS
python3 - <<'PYHBASEASSEMBLYTRIM'
import re
p = 'hbase-assembly/pom.xml'
s = open(p).read()
optional = {
    'hbase-shaded-client', 'hbase-shaded-client-byo-hadoop', 'hbase-shaded-mapreduce',
    'hbase-it', 'hbase-openssl', 'hbase-mapreduce', 'hbase-thrift', 'hbase-rest',
    'hbase-external-blockcache', 'hbase-testing-util', 'hbase-hbtop',
    'hbase-compression-aircompressor', 'hbase-compression-brotli', 'hbase-compression-lz4',
    'hbase-compression-snappy', 'hbase-compression-zstd', 'hbase-backup', 'hbase-shell',
    'jline', 'jaxws-rt', 'opentelemetry-javaagent',
}
def drop(match):
    block = match.group(0)
    artifact = re.search(r'<artifactId>([^<]+)</artifactId>', block)
    return '' if artifact and artifact.group(1) in optional else block
s = re.sub(r'(?ms)^\s*<dependency>.*?^\s*</dependency>\n', drop, s)
open(p, 'w').write(s)
PYHBASEASSEMBLYTRIM

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -G assembly:single -- -Dhadoop.profile=3.0 -DskipTests -Dmaven.test.skip=true -pl hbase-assembly -am

%install
%mvn_install

install -d target/openruyi-dist
tar -xf hbase-assembly/target/hbase-%{version}-bin.tar.gz --strip-components=1 -C target/openruyi-dist
distribution=target/openruyi-dist
install -d %{buildroot}%{hbase_home} %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{_bindir}
cp -a "$distribution/bin" "$distribution/lib" %{buildroot}%{hbase_home}/
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/hbase/
ln -rs %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{hbase_home}/conf
find %{buildroot}%{hbase_home} %{buildroot}%{_sysconfdir}/hbase \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hbase_home}/lib

for command in hbase; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP=\${HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP:-true}
exec %{hbase_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP=true
"$PWD/target/openruyi-dist/bin/hbase" version > hbase-version.txt
grep -F "HBase %{version}" hbase-version.txt

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt
%config(noreplace) %{_sysconfdir}/hbase/
%{_bindir}/hbase
%{hbase_home}/

%changelog
%autochangelog
