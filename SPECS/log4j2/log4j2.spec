# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           log4j2
Version:        2.24.3
Release:        %autorelease
Summary:        Apache Log4j 2 API, core, and integration modules
License:        Apache-2.0
URL:            https://logging.apache.org/log4j/2.x/
VCS:            git:https://github.com/apache/logging-log4j2.git
#!RemoteAsset:  sha256:a7e2290fd22242d85d8423efb8eff5fd7e14f80fed94bc959415d61cb8aa0d11
Source0:        %{maven_central_mirror}/org/apache/logging/log4j/log4j-api/%{version}/log4j-api-%{version}-sources.jar
#!RemoteAsset:  sha256:909158f99135ee7d3cb583e00eac314a22d873aca87440a2a0f20c7e3dc85440
Source1:        %{maven_central_mirror}/org/apache/logging/log4j/log4j-core/%{version}/log4j-core-%{version}-sources.jar
#!RemoteAsset:  sha256:1135a519f0573f07c41757b18cb217cf73be0fffbe448b666b5197823ea489d2
Source2:        %{maven_central_mirror}/org/apache/logging/log4j/log4j-slf4j2-impl/%{version}/log4j-slf4j2-impl-%{version}-sources.jar
#!RemoteAsset:  sha256:c2fda8f2de09d433a10f57643651c6d2981d80813c212c51a054161d8a11f822
Source3:        %{maven_central_mirror}/org/apache/logging/log4j/log4j-1.2-api/%{version}/log4j-1.2-api-%{version}-sources.jar
#!RemoteAsset:  sha256:99e0a6e2a7ea6fb3c9a5714cca42ef486e199b51d74a2e2040c3f421b559f097
Source4:        %{maven_central_mirror}/org/apache/logging/log4j/log4j-layout-template-json/%{version}/log4j-layout-template-json-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.lmax:disruptor)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17

%description
Apache Log4j 2 is a widely used Java logging framework. This package builds
the API, core implementation, SLF4J 2 binding, Log4j 1.2 compatibility API,
and JSON template layout from upstream sources.

Optional integrations for OSGi, JavaMail, JMS, Kafka, ZeroMQ, JAnsi, JCTools,
and Jackson-backed configuration formats are omitted. Core synchronous and
Disruptor-based asynchronous logging, layouts, appenders, rolling files, and
the plugin processor remain enabled.

%prep
%autosetup -c -T
install -d api core slf4j2 api12 json
(cd api && unzip -qq %{SOURCE0})
(cd core && unzip -qq %{SOURCE1})
(cd slf4j2 && unzip -qq %{SOURCE2})
(cd api12 && unzip -qq %{SOURCE3})
(cd json && unzip -qq %{SOURCE4})
cp -p api/META-INF/LICENSE LICENSE
cp -p api/META-INF/NOTICE NOTICE

python3 - <<'PATCH'
import os
import re

# The reduced build does not carry the OSGi/bnd annotation-only ecosystem.
annotations = {
    'ServiceConsumer', 'ServiceProvider', 'ProviderType', 'ConsumerType',
    'BaselineIgnore', 'Header', 'Export', 'Version', 'Open'
}
for module in ('api', 'core', 'slf4j2', 'api12', 'json'):
    for root, dirs, files in os.walk(module):
        for name in files:
            if not name.endswith('.java'):
                continue
            path = os.path.join(root, name)
            lines = open(path, encoding='utf-8').read().splitlines(True)
            result = []
            skip_annotation = False
            for line in lines:
                stripped = line.strip()
                if skip_annotation:
                    if stripped.endswith(')') or stripped.endswith(');'):
                        skip_annotation = False
                    continue
                if re.match(r'^import\s+(?:aQute\.bnd|org\.osgi)\.', line):
                    continue
                match = re.match(r'^\s*@([A-Za-z]+)(\(.*)?\s*$', line)
                if match and match.group(1) in annotations:
                    if line.rstrip().endswith('(') or (match.group(2) and not line.rstrip().endswith(')')):
                        skip_annotation = True
                    continue
                result.append(line)
            open(path, 'w', encoding='utf-8').write(''.join(result))

# Remove the optional OSGi service loader integration while preserving ordinary
# java.util.ServiceLoader discovery.
for name in ('Activator.java', 'OsgiServiceLocator.java', 'ProviderActivator.java'):
    path = 'api/org/apache/logging/log4j/util/' + name
    if os.path.exists(path):
        os.unlink(path)
path = 'api/org/apache/logging/log4j/util/ServiceLoaderUtil.java'
s = open(path).read()
s = re.sub(
    r'final Stream<S> allServices = OsgiServiceLocator\.isAvailable\(\) && callerClass != null\s*'
    r'\? Stream\.concat\(services, OsgiServiceLocator\.loadServices\(serviceType, callerClass, logger\)\)\s*'
    r': services;',
    'final Stream<S> allServices = services;', s, flags=re.S)
open(path, 'w').write(s)

# Remove optional backends whose dependency closure is not useful for the big
# data packages. Rolling gzip compression and the standard appenders remain.
deletions = [
    'core/org/apache/logging/log4j/core/appender/mom',
    'core/org/apache/logging/log4j/core/config/json',
    'core/org/apache/logging/log4j/core/config/yaml',
    'core/org/apache/logging/log4j/core/jackson',
    'core/org/apache/logging/log4j/core/osgi',
]
files = [
    'core/org/apache/logging/log4j/core/appender/SmtpAppender.java',
    'core/org/apache/logging/log4j/core/net/MimeMessageBuilder.java',
    'core/org/apache/logging/log4j/core/net/SmtpManager.java',
    'core/org/apache/logging/log4j/core/pattern/JAnsiTextRenderer.java',
    'core/org/apache/logging/log4j/core/layout/AbstractCsvLayout.java',
    'core/org/apache/logging/log4j/core/layout/CsvLogEventLayout.java',
    'core/org/apache/logging/log4j/core/layout/CsvParameterLayout.java',
    'core/org/apache/logging/log4j/core/layout/AbstractJacksonLayout.java',
    'core/org/apache/logging/log4j/core/layout/JsonLayout.java',
    'core/org/apache/logging/log4j/core/layout/XmlLayout.java',
    'core/org/apache/logging/log4j/core/layout/YamlLayout.java',
    'core/org/apache/logging/log4j/core/layout/JacksonFactory.java',
    'core/org/apache/logging/log4j/core/parser/AbstractJacksonLogEventParser.java',
    'core/org/apache/logging/log4j/core/parser/JsonLogEventParser.java',
    'core/org/apache/logging/log4j/core/parser/XmlLogEventParser.java',
    'core/org/apache/logging/log4j/core/parser/YamlLogEventParser.java',
    'core/org/apache/logging/log4j/core/async/DisruptorBlockingQueueFactory.java',
    'core/org/apache/logging/log4j/core/async/JCToolsBlockingQueueFactory.java',
    'core/org/apache/logging/log4j/core/osgi/BundleContextSelector.java',
]
import shutil
for path in deletions:
    if os.path.isdir(path):
        shutil.rmtree(path)
for path in files:
    if os.path.exists(path):
        os.unlink(path)

path = 'core/org/apache/logging/log4j/core/config/plugins/util/ResolverUtil.java'
s = open(path).read()
s = re.sub(
    r'    private void loadImplementationsInBundle\(final Test test, final String packageName\) \{.*?\n    \}\n\n',
    '    private void loadImplementationsInBundle(final Test test, final String packageName) {\n'
    '        // OSGi bundle resource scanning is not supported in this build.\n'
    '    }\n\n', s, flags=re.S)
open(path, 'w').write(s)

path = 'core/org/apache/logging/log4j/core/layout/GelfLayout.java'
s = open(path).read().replace('JsonLayout.CONTENT_TYPE', '"application/json"')
open(path, 'w').write(s)

# ANSI rendering through JAnsi is optional. Keep the option accepted but emit
# the upstream-style warning instead of requiring the native integration.
path = 'core/org/apache/logging/log4j/core/impl/ThrowableFormatOptions.java'
s = open(path).read()
s = s.replace('import org.apache.logging.log4j.core.pattern.JAnsiTextRenderer;\n', '')
s = s.replace('''                    if (Loader.isJansiAvailable()) {
                        final String styleMapStr = option.equals("ansi")
                                ? Strings.EMPTY
                                : option.substring("ansi(".length(), option.length() - 1);
                        ansiRenderer = new JAnsiTextRenderer(
                                new String[] {null, styleMapStr}, JAnsiTextRenderer.DefaultExceptionStyleMap);
                    } else {
''', '''                    {
''')
open(path, 'w').write(s)

path = 'core/org/apache/logging/log4j/core/pattern/MessagePatternConverter.java'
s = open(path).read()
s = s.replace('''                        if (Loader.isJansiAvailable()) {
                            return new JAnsiTextRenderer(options, JAnsiTextRenderer.DefaultMessageStyleMap);
                        }
''', '''                        if (Loader.isJansiAvailable()) {
                            StatusLogger.getLogger()
                                    .warn("JANSI message rendering is not supported in this build.");
                        }
''')
open(path, 'w').write(s)

# Disruptor 4 folded the sequence-reporting contract into EventHandler.
for path in (
    'core/org/apache/logging/log4j/core/async/AsyncLoggerConfigDisruptor.java',
    'core/org/apache/logging/log4j/core/async/RingBufferLogEventHandler.java',
):
    s = open(path).read()
    s = s.replace('import com.lmax.disruptor.SequenceReportingEventHandler;\n', 'import com.lmax.disruptor.EventHandler;\n')
    s = s.replace('SequenceReportingEventHandler<Log4jEventWrapper>', 'EventHandler<Log4jEventWrapper>')
    s = s.replace('SequenceReportingEventHandler<RingBufferLogEvent>', 'EventHandler<RingBufferLogEvent>')
    s = s.replace('import com.lmax.disruptor.LifecycleAware;\n', '')
    s = s.replace(', LifecycleAware {}', ' {}')
    open(path, 'w').write(s)

# Use the JDK ArrayBlockingQueue fallback. JCTools remains optional upstream.
path = 'json/org/apache/logging/log4j/layout/template/json/util/RecyclerFactories.java'
s = open(path).read()
s = re.sub(r'^import\s+org\.jctools\.queues\.[^;]+;\n', '', s, flags=re.M)
s = s.replace('new MpmcArrayQueue<>(defaultCapacity)', 'new ArrayBlockingQueue<>(defaultCapacity)')
open(path, 'w').write(s)

# The Log4j 1.2 compatibility JMS object renderer is optional.
jms_dir = 'api12/org/apache/log4j/or/jms'
if os.path.isdir(jms_dir):
    shutil.rmtree(jms_dir)
PATCH

python3 - <<'POMS'
import os
modules = {
    'api': ('log4j-api', ''),
    'core': ('log4j-core', '''  <dependencies>
    <dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-api</artifactId><version>%{version}</version></dependency>
    <dependency><groupId>com.lmax</groupId><artifactId>disruptor</artifactId><version>4.0.0</version></dependency>
    <dependency><groupId>org.apache.commons</groupId><artifactId>commons-compress</artifactId><version>1.28.0</version></dependency>
  </dependencies>
'''),
    'slf4j2': ('log4j-slf4j2-impl', '''  <dependencies>
    <dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-api</artifactId><version>%{version}</version></dependency>
    <dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency>
  </dependencies>
'''),
    'api12': ('log4j-1.2-api', '''  <dependencies>
    <dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-api</artifactId><version>%{version}</version></dependency>
    <dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-core</artifactId><version>%{version}</version></dependency>
  </dependencies>
'''),
    'json': ('log4j-layout-template-json', '''  <dependencies>
    <dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-api</artifactId><version>%{version}</version></dependency>
    <dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-core</artifactId><version>%{version}</version></dependency>
  </dependencies>
'''),
}
for module, (artifact, dependencies) in modules.items():
    os.makedirs(module, exist_ok=True)
    with open(module + '/' + artifact + '.pom', 'w') as stream:
        stream.write('<project xmlns="http://maven.apache.org/POM/4.0.0">\n')
        stream.write('  <modelVersion>4.0.0</modelVersion>\n')
        stream.write('  <groupId>org.apache.logging.log4j</groupId>\n')
        stream.write('  <artifactId>' + artifact + '</artifactId>\n')
        stream.write('  <version>%{version}</version>\n')
        stream.write('  <packaging>jar</packaging>\n')
        stream.write(dependencies)
        stream.write('</project>\n')
POMS

%build
annotations="$(xmvn-resolve com.google.code.findbugs:jsr305):$(xmvn-resolve org.jspecify:jspecify):$(xmvn-resolve com.google.errorprone:error_prone_annotations):$(xmvn-resolve com.github.spotbugs:spotbugs-annotations)"
jackson="$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind)"

compile_module() {
    module="$1"
    artifact="$2"
    extra_cp="$3"
    install -d "$module/classes"
    (cd "$module" && find org -type f -name '*.java' ! -name module-info.java -print 2>/dev/null | LC_ALL=C sort > sources.tmp)
    sed "s|^|$module/|" "$module/sources.tmp" > "$module/sources"
    javac --release 8 -encoding UTF-8 -cp "$extra_cp" -d "$module/classes" @"$module/sources"
    (cd "$module" && find . \( -path './classes' -o -path './classes-processed' \) -prune -o \
        -type f ! -name '*.java' ! -name 'sources*' ! -name "$artifact.pom" -print0 | tar --null -cf - -T -) | \
        (cd "$module/classes" && tar xf -)
    jar --create --file "target-$artifact.jar" -C "$module/classes" .
}

compile_module api log4j-api "$annotations"

corecp="target-log4j-api.jar:$(xmvn-resolve com.lmax:disruptor):$(xmvn-resolve org.apache.commons:commons-compress):$jackson:$annotations"
# First compile the processor itself, then run it in a second pass. This is
# required to generate META-INF/org/apache/logging/log4j/core/config/plugins/Log4j2Plugins.dat.
compile_module core log4j-core "$corecp"
install -d core/classes-processed
javac --release 8 -encoding UTF-8 -cp "core/classes:$corecp" \
    -processorpath "core/classes:$corecp" \
    -processor org.apache.logging.log4j.core.config.plugins.processor.PluginProcessor \
    -d core/classes-processed @core/sources
(cd core && find . \( -path './classes' -o -path './classes-processed' \) -prune -o \
    -type f ! -name '*.java' ! -name 'sources*' ! -name 'log4j-core.pom' -print0 | tar --null -cf - -T -) | \
    (cd core/classes-processed && tar xf -)
install -d core/classes-processed/META-INF/services
echo org.apache.logging.log4j.core.impl.Log4jProvider > \
    core/classes-processed/META-INF/services/org.apache.logging.log4j.spi.Provider
echo org.apache.logging.log4j.core.impl.ThreadContextDataProvider > \
    core/classes-processed/META-INF/services/org.apache.logging.log4j.core.util.ContextDataProvider
echo org.apache.logging.log4j.core.message.ExtendedThreadInfoFactory > \
    'core/classes-processed/META-INF/services/org.apache.logging.log4j.message.ThreadDumpMessage$ThreadInfoFactory'
jar --create --file target-log4j-core.jar -C core/classes-processed .

fullcp="target-log4j-api.jar:target-log4j-core.jar:$(xmvn-resolve com.lmax:disruptor):$(xmvn-resolve org.apache.commons:commons-compress):$jackson:$annotations"
compile_module slf4j2 log4j-slf4j2-impl "$fullcp:$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)"
compile_module api12 log4j-1.2-api "$fullcp"
compile_module json log4j-layout-template-json "$fullcp"

%mvn_artifact api/log4j-api.pom target-log4j-api.jar
%mvn_artifact core/log4j-core.pom target-log4j-core.jar
%mvn_artifact slf4j2/log4j-slf4j2-impl.pom target-log4j-slf4j2-impl.jar
%mvn_artifact api12/log4j-1.2-api.pom target-log4j-1.2-api.jar
%mvn_artifact json/log4j-layout-template-json.pom target-log4j-layout-template-json.jar

%install
%mvn_install

%check
jar tf target-log4j-api.jar | grep -Fx 'org/apache/logging/log4j/LogManager.class'
jar tf target-log4j-core.jar | grep -Fx 'org/apache/logging/log4j/core/LoggerContext.class'
jar tf target-log4j-core.jar | grep -Fx 'META-INF/org/apache/logging/log4j/core/config/plugins/Log4j2Plugins.dat'
jar tf target-log4j-core.jar | grep -Fx 'META-INF/services/org.apache.logging.log4j.spi.Provider'
! jar tf target-log4j-core.jar | grep -q '^classes/'
jar tf target-log4j-slf4j2-impl.jar | grep -Fx 'org/apache/logging/slf4j/SLF4JServiceProvider.class'
jar tf target-log4j-1.2-api.jar | grep -Fx 'org/apache/log4j/Logger.class'
jar tf target-log4j-layout-template-json.jar | grep -Fx 'org/apache/logging/log4j/layout/template/json/JsonTemplateLayout.class'

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
