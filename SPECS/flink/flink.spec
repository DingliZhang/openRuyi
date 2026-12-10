# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flink_home   %{_libexecdir}/flink
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           flink
Version:        2.3.1
Release:        %autorelease
Summary:        Distributed stream and batch processing engine
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://flink.apache.org/
VCS:            git:https://github.com/apache/flink.git
#!RemoteAsset:  sha256:1b0218f25ac8b0c5789cd6955140e5557201980899f977ba14b695e27edba214
Source0:        https://downloads.apache.org/flink/flink-%{version}/flink-%{version}-src.tgz

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  hadoop
BuildRequires:  mvn(com.esotericsoftware:kryo) = 5.6.2
BuildRequires:  mvn(commons-collections:commons-collections) = 3.2.2
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap) = 1.3.0
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine) = 2.6
BuildRequires:  mvn(com.ververica:forstjni:0.1.8)
BuildRequires:  mvn(com.ververica:frocksdbjni:8.10.0-ververica-1.0)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.apache.flink:flink-shaded-asm-9)
BuildRequires:  mvn(org.apache.flink:flink-shaded-guava)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jackson)
BuildRequires:  mvn(org.apache.flink:flink-shaded-netty)
BuildRequires:  mvn(org.apache.pekko:pekko-slf4j_2.12) = 1.4.0
BuildRequires:  mvn(org.apache.pekko:pekko-remote_2.12) = 1.4.0
BuildRequires:  mvn(org.apache.flink:flink-shaded-zookeeper-3)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations) = 2.2.41
BuildRequires:  mvn(org.apache.hadoop:hadoop-common) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core) = 3.5.0
BuildRequires:  mvn(at.yawk.lz4:lz4-java) = 1.10.4
BuildRequires:  mvn(io.airlift:aircompressor) = 0.27
BuildRequires:  mvn(com.ibm.icu:icu4j) = 77.1
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin) = 3.1.0
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12.21)

Requires:       java-25-openjdk-headless

%description
Apache Flink runs stateful computations on unbounded and bounded data
streams. It provides APIs for streaming applications and SQL as well as
a distributed runtime.

%prep
%autosetup -n flink-%{version}

# FLINK-40459 enables Maven 3.9 upstream. Keep the Java and dependency checks.
%pom_xpath_set "pom:requireMavenVersion/pom:version[text()='[3.8.6]']" "[3.8.6,4)"
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r com.github.eirslett:frontend-maven-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-jar-plugin flink-runtime-web/pom.xml
%pom_remove_plugin -r :git-commit-id-plugin
%pom_remove_plugin -r org.apache.rat:apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :maven-remote-resources-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-compiler-plugin flink-core || true
python3 - <<'PYFLINKSTARTUP'
p = 'flink-clients/src/main/java/org/apache/flink/client/cli/CliFrontend.java'
s = open(p).read()
old = '''        try {
            retCode = mainInternal(args);
        } finally {
            System.exit(retCode);
        }'''
new = '''        try {
            retCode = mainInternal(args);
        } catch (Throwable t) {
            t.printStackTrace();
        } finally {
            System.exit(retCode);
        }'''
if old in s and 'catch (Throwable t) {\n            t.printStackTrace();' not in s:
    s = s.replace(old, new, 1)
open(p, 'w').write(s)
PYFLINKSTARTUP
python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
s = re.sub(r'(<artifactId>maven-remote-resources-plugin</artifactId>\s*<version>)3\.2\.0(</version>)', r'\g<1>3.1.0\g<2>', s)
s = re.sub(r'(<artifactId>commons-text</artifactId>\s*<version>)1\.10\.0(</version>)', r'\g<1>1.14.0\g<2>', s)
s = re.sub(r'<commons\.io\.version>[^<]+<', '<commons.io.version>2.20.0<', s)
s = re.sub(r'(<artifactId>commons-compress</artifactId>\s*<version>)1\.26\.0(</version>)', r'\g<1>1.28.0\g<2>', s)
s = re.sub(r'<log4j\.version>[^<]+<', '<log4j.version>2.24.3<', s)
s = re.sub(r'<slf4j\.version>[^<]+<', '<slf4j.version>2.0.17<', s)
s = s.replace('log4j-slf4j-impl', 'log4j-slf4j2-impl')
open(p, 'w').write(s)
PYEOF
python3 - <<'PYFLINKCSV'
p = 'flink-formats/flink-csv/pom.xml'
s = open(p).read()
dep = '\n\t\t<dependency>\n\t\t\t<groupId>commons-io</groupId>\n\t\t\t<artifactId>commons-io</artifactId>\n\t\t</dependency>\n'
if '<artifactId>commons-io</artifactId>' not in s:
    s = s.replace('\n\t\t<!-- Table ecosystem and filesystem connector -->', dep + '\n\t\t<!-- Table ecosystem and filesystem connector -->')
open(p, 'w').write(s)
PYFLINKCSV
python3 - <<'PYFLINKANTRUN'
import pathlib
import re
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    s2 = re.sub(r'(<artifactId>maven-antrun-plugin</artifactId>\s*<version>)1\.7(</version>)', r'\g<1>3.1.0\g<2>', s)
    if s2 != s:
        path.write_text(s2)
PYFLINKANTRUN
python3 - <<'PYFLINKLOG4J'
import pathlib
for path in pathlib.Path('.').rglob('pom.xml'):
    s = path.read_text()
    s2 = s.replace('log4j-slf4j-impl', 'log4j-slf4j2-impl')
    if s2 != s:
        path.write_text(s2)
PYFLINKLOG4J
python3 - <<'PYFLINKEXAMPLES'
import pathlib
import re
import shutil
p = pathlib.Path('flink-examples/flink-examples-streaming/pom.xml')
s = p.read_text()
def drop_dependency(match):
    return '' if match.group(1) in {'flink-connector-kafka', 'jcuda', 'jcublas'} else match.group(0)
s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>[^<]+</groupId>\s*<artifactId>([^<]+)</artifactId>.*?</dependency>', drop_dependency, s)
s = re.sub(r'(?ms)\s*<execution>\s*<id>MatrixVectorMul</id>.*?</execution>', '', s)
p.write_text(s)
statemachine = pathlib.Path('flink-examples/flink-examples-streaming/src/main/java/org/apache/flink/streaming/examples/statemachine')
if statemachine.exists():
    shutil.rmtree(statemachine)
gpu = pathlib.Path('flink-examples/flink-examples-streaming/src/main/java/org/apache/flink/streaming/examples/gpu/MatrixVectorMul.java')
if gpu.exists():
    gpu.unlink()
PYFLINKEXAMPLES
%pom_disable_module flink-quickstart
%pom_disable_module flink-python
%pom_disable_module flink-walkthroughs
%pom_disable_module flink-docs
%pom_disable_module flink-gs-fs-hadoop flink-filesystems
%pom_disable_module flink-fs-hadoop-shaded flink-filesystems
%pom_disable_module flink-s3-fs-base flink-filesystems
%pom_disable_module flink-s3-fs-hadoop flink-filesystems
%pom_disable_module flink-s3-fs-presto flink-filesystems
%pom_disable_module flink-s3-fs-native flink-filesystems
%pom_disable_module flink-oss-fs-hadoop flink-filesystems
%pom_disable_module flink-azure-fs-hadoop flink-filesystems
sed -i 's|<flink.hadoop.version>2.10.2</flink.hadoop.version>|<flink.hadoop.version>3.5.0</flink.hadoop.version>|' pom.xml
sed -i 's|<zookeeper.version>3.7.2</zookeeper.version>|<zookeeper.version>3.8.6</zookeeper.version>|' pom.xml
sed -i 's|<lz4.version>1.10.3</lz4.version>|<lz4.version>1.10.4</lz4.version>|' pom.xml
sed -i 's|<version>67.1</version>|<version>77.1</version>|' flink-table/flink-table-common/pom.xml
sed -i 's|<artifactId>hadoop-hdfs</artifactId>|<artifactId>hadoop-hdfs-client</artifactId>|g' pom.xml flink-filesystems/flink-hadoop-fs/pom.xml flink-runtime/pom.xml
%pom_remove_dep org.codehaus.jackson:jackson-mapper-asl flink-filesystems/flink-hadoop-fs/pom.xml
%pom_remove_dep org.javassist:javassist flink-runtime/pom.xml
%pom_remove_dep com.github.oshi:oshi-core flink-runtime/pom.xml
%pom_remove_dep org.xerial.snappy:snappy-java flink-runtime/pom.xml
%pom_remove_dep tools.profiler:async-profiler flink-runtime/pom.xml
%pom_remove_dep org.apache.flink:flink-gs-fs-hadoop flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-oss-fs-hadoop flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-s3-fs-native flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-s3-fs-presto flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-s3-fs-hadoop flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-azure-fs-hadoop flink-dist/pom.xml
%pom_remove_dep javax.activation:javax.activation-api flink-dist/pom.xml
%pom_remove_dep javax.xml.bind:jaxb-api flink-dist/pom.xml
%pom_xpath_remove "//pom:execution[pom:id='copy-javax-jars']" flink-dist/pom.xml
%pom_xpath_remove "//pom:execution[pom:id='bundle-java11-exclusive-dependencies']" flink-dist/pom.xml
%pom_remove_plugin org.apache.maven.plugins:maven-jar-plugin flink-dist/pom.xml
%pom_xpath_remove "//pom:execution[pom:id='plugins']" flink-dist/pom.xml
python3 - <<'PYFLINKDIST'
import re
p = 'flink-dist/pom.xml'
s = open(p).read()
omitted = (
    'flink-kubernetes',
    'flink-table-api-java-uber',
    'flink-table-runtime',
    'flink-table-planner-loader',
    'flink-table-planner_',
    'flink-sql-client',
    'flink-examples-table_',
    'flink-external-resource-gpu',
    'flink-metrics-dropwizard',
    'flink-metrics-graphite',
    'flink-metrics-influxdb',
    'flink-metrics-prometheus',
    'flink-metrics-jmx',
    'flink-metrics-statsd',
    'flink-metrics-datadog',
    'flink-metrics-slf4j',
    'flink-metrics-otel',
    'flink-cep',
    'flink-state-processor-api',
    'flink-python',
    'flink-shaded-netty-tcnative-dynamic',
)
def drop(match):
    artifact = match.group(1)
    return '' if any(artifact == item or artifact.startswith(item) for item in omitted) else match.group(0)
s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>org\.apache\.flink</groupId>\s*<artifactId>([^<]+)</artifactId>.*?</dependency>', drop, s)
open(p, 'w').write(s)
PYFLINKDIST
python3 - <<'PYFLINKRUNTIME'
import re
# The runtime only uses three Swagger annotations. Depend on the small
# annotation artifact directly instead of the full shaded Swagger runtime.
p = 'flink-runtime/pom.xml'
s = open(p).read()
s = re.sub(r'(?ms)(<dependency>\s*<groupId>)org\.apache\.flink(</groupId>\s*<artifactId>)flink-shaded-swagger(</artifactId>\s*<version>)\$\{flink\.shaded\.version\}(</version>)', r'\g<1>io.swagger.core.v3\g<2>swagger-annotations\g<3>2.2.41\g<4>', s, count=1)
open(p, 'w').write(s)
# OSHI-backed system metrics are optional. Keep the standard JVM metrics and
# omit the native/JNA-dependent probe.
p = 'flink-runtime/src/main/java/org/apache/flink/runtime/metrics/util/MetricUtils.java'
s = open(p).read()
s = s.replace('import static org.apache.flink.runtime.metrics.util.SystemResourcesMetricsInitializer.instantiateSystemMetrics;\n', '')
s = s.replace('        systemResourceProbeInterval.ifPresent(\n                interval -> instantiateSystemMetrics(processMetricGroup, interval));\n', '')
open(p, 'w').write(s)
for path in (
    'flink-runtime/src/main/java/org/apache/flink/runtime/metrics/util/SystemResourcesCounter.java',
    'flink-runtime/src/main/java/org/apache/flink/runtime/metrics/util/SystemResourcesMetricsInitializer.java',
):
    try:
        import os
        os.unlink(path)
    except FileNotFoundError:
        pass
# Preserve the compression decorator API but make the optional Snappy backend
# fail explicitly if selected; uncompressed state snapshots remain available.
p = 'flink-runtime/src/main/java/org/apache/flink/runtime/state/SnappyStreamCompressionDecorator.java'
s = open(p).read()
s = s.replace('import org.xerial.snappy.SnappyFramedInputStream;\n', '')
s = s.replace('import org.xerial.snappy.SnappyFramedOutputStream;\n', '')
s = s.replace('return new SnappyFramedOutputStream(stream, COMPRESSION_BLOCK_SIZE, MIN_COMPRESSION_RATIO);', 'throw new UnsupportedOperationException("Snappy state compression is not included in this build");')
s = s.replace('return new SnappyFramedInputStream(stream, false);', 'throw new UnsupportedOperationException("Snappy state compression is not included in this build");')
open(p, 'w').write(s)
# JCIP annotations are documentation-only in this build.
for path in (
    'flink-runtime/src/main/java/org/apache/flink/runtime/checkpoint/filemerging/FileMergingMetricGroup.java',
    'flink-runtime/src/main/java/org/apache/flink/runtime/io/network/partition/hybrid/tiered/tier/disk/SubpartitionDiskCacheManager.java',
    'flink-runtime/src/main/java/org/apache/flink/runtime/io/network/partition/hybrid/tiered/tier/remote/SubpartitionRemoteCacheManager.java',
):
    s = open(path).read()
    s = re.sub(r'import net\.jcip\.annotations\.[A-Za-z]+;\n', '', s)
    s = re.sub(r'@ThreadSafe\n', '', s)
    s = re.sub(r'\s*@GuardedBy\("[^"]+"\)\n', '\n', s)
    open(path, 'w').write(s)
# Remove both Optional<Duration> entry points into the omitted OSHI probe.
p = 'flink-runtime/src/main/java/org/apache/flink/runtime/metrics/util/MetricUtils.java'
s = open(p).read()
s = s.replace('        systemResourceProbeInterval.ifPresent(\n                interval -> instantiateSystemMetrics(processMetricGroup, interval));\n', '')
s = s.replace('        if (systemResourceProbeInterval.isPresent()) {\n            instantiateSystemMetrics(taskManagerMetricGroup, systemResourceProbeInterval.get());\n        }\n', '')
open(p, 'w').write(s)
# The async-profiler integration is optional REST/TaskManager tooling. Keep the
# API endpoint alive but report profiling as unavailable in this offline build.
p = 'flink-runtime/src/main/java/org/apache/flink/runtime/util/profiler/ProfilingService.java'
s = open(p).read()
s = s.replace('import one.profiler.AsyncProfiler;\n', '')
s = re.sub(
    r'(?ms)    public CompletableFuture<ProfilingInfo> requestProfiling\(.*?\n    private void stopProfiling.*?\n    private void rollingClearing',
    '''    public CompletableFuture<ProfilingInfo> requestProfiling(
            String resourceID, long duration, ProfilingInfo.ProfilingMode mode) {
        ProfilingInfo profilingInfo = ProfilingInfo.create(duration, mode);
        profilingMap.putIfAbsent(resourceID, new ArrayDeque<>());
        profilingMap.get(resourceID).addFirst(profilingInfo);
        return CompletableFuture.completedFuture(
                profilingInfo.fail("Async-profiler is not included in this build"));
    }

    private void rollingClearing''',
    s,
    count=1,
)
open(p, 'w').write(s)
PYFLINKRUNTIME
python3 - <<'PYFLINKDISTEXEC'
import re
p = 'flink-dist/pom.xml'
s = open(p).read()
s = re.sub(r'(?ms)^\s*<plugin>\s*<groupId>org\.codehaus\.mojo</groupId>\s*<artifactId>exec-maven-plugin</artifactId>.*?</plugin>\s*', '', s)
open(p, 'w').write(s)
PYFLINKDISTEXEC
python3 - <<'PYFLINKCLI'
p = 'flink-yarn/src/main/java/org/apache/flink/yarn/cli/AbstractYarnCli.java'
s = open(p).read()
s = s.replace('commandLine.getOptionValue(addressOption.getOpt(), null)',
              'commandLine.getOptionValue(addressOption.getOpt(), (String) null)')
open(p, 'w').write(s)
PYFLINKCLI
%pom_disable_module flink-parquet flink-formats

# The package build skips Maven tests, so the reactor does not produce test JARs.
python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
for artifact in ['junit-bom', 'netty-bom', 'testcontainers-bom']:
    s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>[^<]+</groupId>\s*<artifactId>' + artifact + r'</artifactId>.*?</dependency>', '\n', s)
open(p, 'w').write(s)
PYEOF

%pom_xpath_remove -r "//pom:dependency[
    pom:groupId='org.apache.flink' and pom:scope='test' and
    (pom:type='test-jar' or pom:classifier='tests')]"
%pom_xpath_remove '//pom:execution[pom:id="build-test-jars"]' flink-python
%pom_xpath_remove '//pom:plugin[pom:artifactId="maven-dependency-plugin"]/pom:executions/pom:execution[
    pom:configuration/pom:outputDirectory[normalize-space()="${project.build.directory}/test-dependencies"]]' flink-python

python3 - <<'PYFLINKDISTASSEMBLY'
import re
p = 'flink-dist/src/main/assemblies/bin.xml'
s = open(p).read()
def drop_file(source, artifact):
    return re.sub(r'(?ms)^\s*<file>\s*<source>[^<]*' + artifact + r'[^<]*</source>.*?^\s*</file>\n', '', source)

for artifact in ('flink-table-api-java-uber', 'flink-table-runtime', 'flink-table-planner-loader', 'flink-cep'):
    s = drop_file(s, artifact)
open(p, 'w').write(s)

for p in ('flink-dist/src/main/assemblies/opt.xml', 'flink-dist/src/main/assemblies/plugins.xml'):
    s = open(p).read()
    for artifact in (
        'flink-table-planner_', 'flink-sql-client', 'flink-sql-gateway',
        'flink-state-processor-api', 'flink-s3-fs-', 'flink-oss-fs-hadoop',
        'flink-azure-fs-hadoop', 'flink-gs-fs-hadoop', 'flink-python',
        'flink-metrics-dropwizard', 'flink-metrics-graphite',
        'flink-metrics-influxdb', 'flink-metrics-prometheus', 'flink-metrics-jmx',
        'flink-metrics-statsd', 'flink-metrics-datadog', 'flink-metrics-slf4j',
        'flink-metrics-otel', 'flink-external-resource-gpu'):
        s = drop_file(s, artifact)
    open(p, 'w').write(s)
PYFLINKDISTASSEMBLY

%build
export JAVA_HOME=%{java_home}
python3 - <<'PYFLINKJAVA25'
p = 'flink-dist/src/main/flink-bin/bin/config.sh'
s = open(p).read()
s = s.replace('if [[ $(( $JAVA_SPEC_VERSION > 17 )) == 1 ]]; then', 'if [[ $(( $JAVA_SPEC_VERSION > 17 && $JAVA_SPEC_VERSION < 25 )) == 1 ]]; then')
open(p, 'w').write(s)
PYFLINKJAVA25
%mvn_build -j -f -- -Dscala.version=2.12.21 -Dremoteresources.skip=true -pl flink-dist -am

%install
%mvn_install

distribution=flink-dist/target/flink-%{version}-bin/flink-%{version}
install -d %{buildroot}%{flink_home} %{buildroot}%{_sysconfdir}/flink %{buildroot}%{_bindir}
mkdir -p "$distribution/log"
cp "$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)" "$distribution/lib/slf4j-api-2.0.17.jar"
cp "$(xmvn-resolve org.apache.logging.log4j:log4j-slf4j2-impl:2.24.3)" "$distribution/lib/log4j-slf4j2-impl-2.24.3.jar"
cp -a "$distribution/bin" "$distribution/lib" "$distribution/opt" "$distribution/plugins" %{buildroot}%{flink_home}/
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/flink/
ln -rs %{buildroot}%{_sysconfdir}/flink %{buildroot}%{flink_home}/conf
find %{buildroot}%{flink_home} %{buildroot}%{_sysconfdir}/flink \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{flink_home}/lib %{buildroot}%{flink_home}/opt

for command in flink sql-client.sh; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
exec %{flink_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
dist="$PWD/flink-dist/target/flink-%{version}-bin/flink-%{version}"
mkdir -p "$dist/log"
distjar=$(echo "$dist"/lib/flink-dist*.jar)
echo "diagnostic-distjar=$distjar"
if ! java -cp "$dist/bin/bash-java-utils.jar:$distjar" org.apache.flink.runtime.util.bash.BashJavaUtils UPDATE_AND_GET_FLINK_CONFIGURATION --configDir "$dist/conf" -flatten > bash-java-utils.txt 2>&1; then
    cat bash-java-utils.txt
    exit 1
fi
cat bash-java-utils.txt
cp "$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)" "$dist/lib/slf4j-api-2.0.17.jar"
cp "$(xmvn-resolve org.apache.logging.log4j:log4j-slf4j2-impl:2.24.3)" "$dist/lib/log4j-slf4j2-impl-2.24.3.jar"
export HADOOP_CLASSPATH="/usr/libexec/hadoop/share/hadoop/common/lib/*:/usr/libexec/hadoop/share/hadoop/common/*:/usr/libexec/hadoop/share/hadoop/hdfs/lib/*:/usr/libexec/hadoop/share/hadoop/hdfs/*:/usr/libexec/hadoop/share/hadoop/yarn/lib/*:/usr/libexec/hadoop/share/hadoop/yarn/*:/usr/libexec/hadoop/share/hadoop/mapreduce/lib/*:/usr/libexec/hadoop/share/hadoop/mapreduce/*"
set +e
"$dist/bin/flink" --version > flink-version.txt 2>&1
rc=$?
set -e
echo flink-version-rc=$rc
if [ "$rc" -ne 0 ]; then
    cat flink-version.txt
    for log in "$dist"/log/flink-*-client-*.log; do [ -f "$log" ] && { echo "=== $log"; cat "$log"; }; done
    exit 1
fi
cat flink-version.txt
grep -F "Version: %{version}" flink-version.txt

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%config(noreplace) %{_sysconfdir}/flink/
%{_bindir}/flink
%{_bindir}/sql-client.sh
%{flink_home}/

%changelog
%autochangelog
