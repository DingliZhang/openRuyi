# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentelemetry-javaagent
Version:        2.34.0
Release:        %autorelease
Summary:        OpenTelemetry base Java agent for JVM applications
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://opentelemetry.io/docs/zero-code/java/agent/
VCS:            git:https://github.com/open-telemetry/opentelemetry-java-instrumentation.git
#!RemoteAsset:  sha256:6cfb3a653ea934b8815e371a318ce1f653d10373906e9e342c65fc20c187fb65
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-java-instrumentation/tar.gz/refs/tags/v%{version}#/opentelemetry-java-instrumentation-%{version}.tar.gz
#!RemoteAsset:  sha256:1a8c6b9410b1226d18f799ef2b1551a738c80e3cf5162c4954fdc0766aff1e41
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/javaagent/%{name}/%{version}/%{name}-%{version}.pom
# Compile-only application APIs for the historical instrumentation bridges.
# The incubating gauges moved packages twice. ExtendedTracer and ExtendedLogger
# subsequently changed their return types. None of these SDKs is installed.
#!RemoteAsset:  sha256:b4b17b8ba527a3f6e278599a4ec2feffb85709feaa53ff48e1b7756b94073af3
Source2:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v1.31.0#/opentelemetry-java-1.31.0.tar.gz
#!RemoteAsset:  sha256:2934f82ab53f450fd5d2c7a0d1381d2a5082f99c40ffe77aac259b2f559265ee
Source3:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v1.37.0#/opentelemetry-java-1.37.0.tar.gz
#!RemoteAsset:  sha256:2e6c06a8b88223caeed59aee1d6e8ef5a3a464597962165a2a7f6d64c79ace61
Source4:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v1.42.0#/opentelemetry-java-1.42.0.tar.gz
Source5:        AgentAssembler.java
#!RemoteAsset:  sha256:dcf44dbf6b584381e9233c3dddc405728b972740c31e9ea1b4e78a63d481b9ce
Source6:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v1.50.0#/opentelemetry-java-1.50.0.tar.gz
#!RemoteAsset:  sha256:2f12670a54c7896b5a002d93c8913de41add32c09f0d507318792575f414fcc9
Source7:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v1.47.0#/opentelemetry-java-1.47.0.tar.gz
#!RemoteAsset:  sha256:8672c3437c9a722c7539fee0125da225de64d8ba42f656b77a77ab1b472c4b37
Source8:        https://codeload.github.com/open-telemetry/opentelemetry-java/tar.gz/refs/tags/v1.56.0#/opentelemetry-java-1.56.0.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.auto.service:auto-service-annotations)
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.auto:auto-common)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(de.jflex:cup_runtime)
BuildRequires:  mvn(de.jflex:jflex)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api-incubator)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-context)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-logging)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-otlp)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-otlp-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-exporter-sender-jdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-declarative-config)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-declarative-config-jackson2)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-incubator)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-logs)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-metrics)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-trace)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-dep)
BuildRequires:  mvn(org.jctools:jctools-core)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.slf4j:slf4j-simple:2)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
The OpenTelemetry base Java agent connects application API calls to the
OpenTelemetry SDK. It provides executor context propagation, API bridges,
annotation instrumentation, logging and OTLP over HTTP. Its instrumentation
set follows the upstream baseJavaagentJar target used for custom agents.

%prep
%autosetup -n opentelemetry-java-instrumentation-%{version}

rm -rf gradle/wrapper
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE5} .
tar -xf %{SOURCE2} --wildcards '*/api/all/src/main/java/*' '*/extensions/incubator/src/main/java/*'
tar -xf %{SOURCE3} --wildcards '*/api/all/src/main/java/*' '*/api/incubator/src/main/java/*'
tar -xf %{SOURCE8} --wildcards '*/api/all/src/main/java/*' '*/api/incubator/src/main/java/*'
tar -xf %{SOURCE7} --wildcards '*/api/incubator/src/main/java/*' '*/api/all/src/main/java/*'
tar -xf %{SOURCE6} --wildcards '*/api/incubator/src/main/java/*' '*/api/all/src/main/java/*'
tar -xf %{SOURCE4} --wildcards '*/api/incubator/src/main/java/*'

# The agent uses stable SDK configuration types. Keep the application
# side of the bridge on the incubating API from 1.56.
sed -i 's/^import io\.opentelemetry\.api\.incubator\.config\.DeclarativeConfigProperties;/import io.opentelemetry.api.config.DeclarativeConfigProperties;/' \
    $(find instrumentation/opentelemetry-api/opentelemetry-api-1.56/javaagent/src/main/java -name ApplicationDeclarativeConfigProperties156Incubator.java)
find declarative-config-bridge instrumentation-api{,-incubator} javaagent-{extension-api,tooling} \
    sdk-autoconfigure-support -path '*/src/main/java/*.java' ! -name '*ComponentProvider.java' -exec sed -i \
    's/io\.opentelemetry\.api\.incubator\.config\.DeclarativeConfig/io.opentelemetry.api.config.DeclarativeConfig/g' {} +

# JFlex 1.7 exposes the EOF flag directly in its generated scanner.
sed -i 's/sanitizer.yyatEOF()/sanitizer.zzAtEOF/' instrumentation-api-incubator/src/main/jflex/SqlSanitizer*.jflex

# Preserve the notices accompanying the classes isolated inside the agent.
cp -p %{_datadir}/licenses/byte-buddy-dep/NOTICE NOTICE-byte-buddy
cp -p %{_datadir}/licenses/objectweb-asm/LICENSE.txt LICENSE-asm
cp -p %{_datadir}/licenses/slf4j/LICENSE.txt LICENSE-slf4j

%build
mkdir -p out/{core,generated,tools,modules}
java -cp "$(xmvn-resolve -c de.jflex:jflex de.jflex:cup_runtime)" jflex.Main -d out/generated \
    instrumentation-api-incubator/src/main/jflex/SqlSanitizer*.jflex

# Compile the agent bootstrap, tools and autoconfiguration using the system SDK.
# Keep the JPMS helpers at Java 9 so Byte Buddy can move the virtual field
# implementation classes without retaining incompatible private nest members.
cp=$(xmvn-resolve -c com.google.auto.service:auto-service com.google.auto.service:auto-service-annotations \
    com.google.auto.value:auto-value com.google.auto.value:auto-value-annotations \
    com.google.auto:auto-common com.google.code.findbugs:jsr305 com.google.code.findbugs:findbugs-annotations \
    com.google.errorprone:error_prone_annotations com.google.guava:guava com.google.guava:failureaccess \
    io.opentelemetry:opentelemetry-{api,api-incubator,context,sdk,sdk-logs,sdk-common,sdk-trace,sdk-metrics,sdk-extension-autoconfigure,sdk-extension-autoconfigure-spi,exporter-logging} \
    com.fasterxml.jackson.core:jackson-{annotations,core,databind} \
    com.fasterxml.jackson.dataformat:jackson-dataformat-yaml org.yaml:snakeyaml \
    io.opentelemetry:opentelemetry-{common,sdk-extension-incubator,sdk-extension-declarative-config,sdk-extension-declarative-config-jackson2} \
    io.opentelemetry.semconv:opentelemetry-semconv net.bytebuddy:byte-buddy-dep \
    org.jetbrains:annotations org.jspecify:jspecify org.ow2.asm:asm{,-tree,-analysis,-util,-commons} \
    org.slf4j:slf4j-api:2 org.slf4j:slf4j-simple:2)
find out/generated instrumentation/executors/bootstrap/src/main/java instrumentation/internal/internal-application-logger/bootstrap/src/main/java \
     javaagent-{bootstrap,extension-api,internal-logging-application,internal-logging-simple,tooling,tooling/javaagent-tooling-java9}/src/main/java \
     instrumentation-{api,api-incubator,annotations-support,annotations}/src/main/java \
     muzzle/src/main/java declarative-config-bridge/src/main/java sdk-autoconfigure-support/src/main/java -name '*.java' |sort >out/core.args
javac --release 9 -encoding UTF-8 -cp "$cp" -proc:full -d out/core @out/core.args

# The upstream Shadow tasks prefix the application API for compilation.
# Compile-only signatures from old releases never reach the packaged agent.
javac --release 11 -encoding UTF-8 -cp "out/core:$cp" -proc:none -d out/tools AgentAssembler.java
javac --release 11 -encoding UTF-8 -cp "$cp" -proc:none -sourcepath opentelemetry-java-1.31.0/api/all/src/main/java -d out/incubator \
    opentelemetry-java-1.31.0/extensions/incubator/src/main/java/io/opentelemetry/extension/incubator/metrics/*.java
javac --release 11 -encoding UTF-8 -cp "$cp" -proc:none -sourcepath opentelemetry-java-1.37.0/api/all/src/main/java -d out/incubator37 \
    opentelemetry-java-1.37.0/api/incubator/src/main/java/io/opentelemetry/api/incubator/metrics/*.java
javac --release 11 -encoding UTF-8 -cp "$cp" -proc:none -d out/incubator42 \
    opentelemetry-java-1.42.0/api/incubator/src/main/java/io/opentelemetry/api/incubator/{trace/ExtendedTracer,logs/ExtendedLogger}.java \
    opentelemetry-java-1.42.0/api/incubator/src/main/java/io/opentelemetry/api/incubator/metrics/Extended{Double,Long}{Gauge,Histogram,Counter,UpDownCounter}.java
java -Dapplication.output=out/api42 -cp "out/tools:out/core:$cp" AgentAssembler application out/incubator42
javac --release 11 -encoding UTF-8 -cp "$cp" -proc:none -d out/incubator47 \
    -sourcepath opentelemetry-java-1.47.0/api/incubator/src/main/java:opentelemetry-java-1.47.0/api/all/src/main/java \
    opentelemetry-java-1.47.0/api/incubator/src/main/java/io/opentelemetry/api/incubator/logs/{ExtendedLogger,ExtendedLogRecordBuilder}.java
java -Dapplication.output=out/api47 -cp "out/tools:out/core:$cp" AgentAssembler application out/incubator47
javac --release 11 -encoding UTF-8 -cp "$cp" -proc:none -d out/incubator50 \
    -sourcepath opentelemetry-java-1.50.0/api/incubator/src/main/java:opentelemetry-java-1.50.0/api/all/src/main/java \
    opentelemetry-java-1.50.0/api/incubator/src/main/java/io/opentelemetry/api/incubator/logs/{ExtendedLogger,ExtendedLogRecordBuilder}.java
java -Dapplication.output=out/api50 -cp "out/tools:out/core:$cp" AgentAssembler application out/incubator50
javac --release 11 -encoding UTF-8 -cp "$cp" -proc:none -d out/incubator56 \
    -sourcepath opentelemetry-java-1.56.0/api/incubator/src/main/java:opentelemetry-java-1.56.0/api/all/src/main/java \
    opentelemetry-java-1.56.0/api/incubator/src/main/java/io/opentelemetry/api/incubator/config/{ConfigProvider,DeclarativeConfigProperties,DeclarativeConfigException}.java
java -Dapplication.output=out/api56 -cp "out/tools:out/core:$cp" AgentAssembler application out/incubator56
# Shadow rewrites this compile-only placeholder to java.lang.ClassLoader.
javac --release 8 -d out/stubs $(find instrumentation/internal/internal-class-loader/compile-stub/src/main/java -name '*.java')
api=$(xmvn-resolve -c io.opentelemetry:opentelemetry-{api,api-incubator,context,common})
java -cp "out/tools:out/core:$cp" AgentAssembler application out/core "$api"
java -Dapplication.output=out/api31 -cp "out/tools:out/core:$cp" AgentAssembler application out/incubator
java -Dapplication.output=out/api37 -cp "out/tools:out/core:$cp" AgentAssembler application out/incubator37

# Compile the baseJavaagentJar instrumentation set against each compatible ABI.
build_modules() {
    paths=$1
    shift
    find "$@" -name '*.java' |sort >out/modules.args
    javac --release 8 -encoding UTF-8 -cp "$paths:out/application:out/core:out/modules:$cp" -proc:full -d out/modules @out/modules.args
}
bridge=instrumentation/opentelemetry-api/opentelemetry-api-1
build_modules out/api31 "$bridge".{0,4,10,15,27,31}/javaagent/src/main/java
build_modules out/api37:out/api31 "$bridge".{32,37}/javaagent/src/main/java
build_modules out/api42 "$bridge".{38,40,42}/javaagent/src/main/java
build_modules out/api47 "$bridge".47/javaagent/src/main/java
build_modules out/api50 "$bridge".50/javaagent/src/main/java
build_modules out/api56 "$bridge".56/javaagent/src/main/java
build_modules out/stubs "$bridge".{57,59,63,65}/javaagent/src/main/java \
    instrumentation/{executors,internal/internal-*,opentelemetry-instrumentation-api/opentelemetry-instrumentation-api-1.14,opentelemetry-instrumentation-annotations-1.16}/javaagent/src/main/java

# The upstream Muzzle plugin records API references and helper classes.
# Preserve the bootstrap and private class loader layout of baseJavaagentJar.
mkdir -p out/instrumented
cp -a out/modules/. out/instrumented/
java -cp "out/tools:out/core:out/modules:out/application:out/api31:out/api50:out/stubs:$cp" AgentAssembler muzzle out/instrumented
deps=$(xmvn-resolve -c \
    io.opentelemetry:opentelemetry-{api,api-incubator,context,sdk,sdk-logs,sdk-common,sdk-trace,sdk-metrics,sdk-extension-autoconfigure,sdk-extension-autoconfigure-spi} \
    io.opentelemetry:opentelemetry-exporter-{logging,common,otlp,otlp-common,sender-jdk} \
    com.fasterxml.jackson.core:jackson-{annotations,core,databind} \
    com.fasterxml.jackson.dataformat:jackson-dataformat-yaml org.yaml:snakeyaml \
    io.opentelemetry:opentelemetry-{common,sdk-extension-incubator,sdk-extension-declarative-config,sdk-extension-declarative-config-jackson2} \
    io.opentelemetry.semconv:opentelemetry-semconv net.bytebuddy:byte-buddy-dep \
    org.jctools:jctools-core org.ow2.asm:asm{,-tree,-analysis,-util,-commons} \
    org.slf4j:slf4j-api:2 org.slf4j:slf4j-simple:2)
java -cp "out/tools:out/core:$cp" AgentAssembler agent out/core out/instrumented \
    sdk-autoconfigure-support/src/main/resources "$deps"
cat >out/manifest <<'END'
Main-Class: io.opentelemetry.javaagent.OpenTelemetryAgent
Agent-Class: io.opentelemetry.javaagent.OpenTelemetryAgent
Premain-Class: io.opentelemetry.javaagent.OpenTelemetryAgent
Can-Redefine-Classes: true
Can-Retransform-Classes: true
Implementation-Title: OpenTelemetry Javaagent
Implementation-Version: %{version}

END
jar --create --file opentelemetry-javaagent.jar --manifest out/manifest -C out/distribution .

%mvn_artifact pom.xml %{name}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-asm LICENSE-slf4j NOTICE-byte-buddy

%changelog
%autochangelog
