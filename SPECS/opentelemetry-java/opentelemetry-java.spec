# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           opentelemetry-java
Version:        1.29.0
Release:        %autorelease
Summary:        OpenTelemetry Java API and semantic conventions
License:        Apache-2.0
URL:            https://opentelemetry.io/
VCS:            git:https://github.com/open-telemetry/opentelemetry-java.git
#!RemoteAsset:  sha256:52b692176570ab43904d3d0c3f984820ed6118edac8d3a15397632c8c8f70208
Source0:        %{maven_central_mirror}/io/opentelemetry/opentelemetry-context/%{version}/opentelemetry-context-%{version}-sources.jar
#!RemoteAsset:  sha256:590e2b158d2199796bf50a21f06f982d73e655a90acd818040c7cabedd02aec2
Source1:        %{maven_central_mirror}/io/opentelemetry/opentelemetry-api/%{version}/opentelemetry-api-%{version}-sources.jar
#!RemoteAsset:  sha256:da83091e8f820a56844a25879fbf924cc1b6797efcf155f0bb1a688c079f469b
Source2:        %{maven_central_mirror}/io/opentelemetry/semconv/opentelemetry-semconv/1.29.0-alpha/opentelemetry-semconv-1.29.0-alpha-sources.jar
Source3:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
%description
Source-built OpenTelemetry Java context, API, and semantic convention
artifacts required by Apache HBase tracing integration.
%prep
%autosetup -c -T
mkdir context api semconv
unzip -q %{SOURCE0} -d context
unzip -q %{SOURCE1} -d api
unzip -q %{SOURCE2} -d semconv
cp -p %{SOURCE3} LICENSE
python3 - <<'PY'
import pathlib
for rel in [
    'api/io/opentelemetry/api/baggage/ImmutableEntry.java',
    'api/io/opentelemetry/api/baggage/ImmutableEntryMetadata.java',
    'api/io/opentelemetry/api/internal/ImmutableSpanContext.java',
    'api/io/opentelemetry/api/trace/ArrayBasedTraceState.java',
]:
    p = pathlib.Path(rel)
    s = p.read_text()
    s = s.replace('import com.google.auto.value.AutoValue;\n', '')
    s = s.replace('@AutoValue\n', '')
    p.write_text(s)
PY
cat > api/io/opentelemetry/api/baggage/AutoValue_ImmutableEntry.java <<'JAVA'
package io.opentelemetry.api.baggage;
import java.util.Objects;
final class AutoValue_ImmutableEntry extends ImmutableEntry {
  private final String value;
  private final BaggageEntryMetadata metadata;
  AutoValue_ImmutableEntry(String value, BaggageEntryMetadata metadata) {
    this.value = Objects.requireNonNull(value);
    this.metadata = Objects.requireNonNull(metadata);
  }
  @Override public String getValue() { return value; }
  @Override public BaggageEntryMetadata getMetadata() { return metadata; }
  @Override public boolean equals(Object o) {
    if (!(o instanceof BaggageEntry)) return false;
    BaggageEntry other = (BaggageEntry) o;
    return value.equals(other.getValue()) && metadata.equals(other.getMetadata());
  }
  @Override public int hashCode() { return Objects.hash(value, metadata); }
  @Override public String toString() { return value + "=" + metadata; }
}
JAVA
cat > api/io/opentelemetry/api/baggage/AutoValue_ImmutableEntryMetadata.java <<'JAVA'
package io.opentelemetry.api.baggage;
import java.util.Objects;
final class AutoValue_ImmutableEntryMetadata extends ImmutableEntryMetadata {
  private final String value;
  AutoValue_ImmutableEntryMetadata(String value) { this.value = Objects.requireNonNull(value); }
  @Override public String getValue() { return value; }
  @Override public boolean equals(Object o) {
    return o instanceof BaggageEntryMetadata && value.equals(((BaggageEntryMetadata) o).getValue());
  }
  @Override public int hashCode() { return value.hashCode(); }
  @Override public String toString() { return value; }
}
JAVA
cat > api/io/opentelemetry/api/internal/AutoValue_ImmutableSpanContext.java <<'JAVA'
package io.opentelemetry.api.internal;
import io.opentelemetry.api.trace.TraceFlags;
import io.opentelemetry.api.trace.TraceState;
import java.util.Objects;
final class AutoValue_ImmutableSpanContext extends ImmutableSpanContext {
  private final String traceId, spanId;
  private final TraceFlags traceFlags;
  private final TraceState traceState;
  private final boolean remote, valid;
  AutoValue_ImmutableSpanContext(String traceId, String spanId, TraceFlags traceFlags,
      TraceState traceState, boolean remote, boolean valid) {
    this.traceId = Objects.requireNonNull(traceId);
    this.spanId = Objects.requireNonNull(spanId);
    this.traceFlags = Objects.requireNonNull(traceFlags);
    this.traceState = Objects.requireNonNull(traceState);
    this.remote = remote;
    this.valid = valid;
  }
  @Override public String getTraceId() { return traceId; }
  @Override public String getSpanId() { return spanId; }
  @Override public TraceFlags getTraceFlags() { return traceFlags; }
  @Override public TraceState getTraceState() { return traceState; }
  @Override public boolean isRemote() { return remote; }
  @Override public boolean isValid() { return valid; }
  @Override public boolean equals(Object o) {
    if (!(o instanceof io.opentelemetry.api.trace.SpanContext)) return false;
    io.opentelemetry.api.trace.SpanContext other = (io.opentelemetry.api.trace.SpanContext) o;
    return traceId.equals(other.getTraceId()) && spanId.equals(other.getSpanId())
        && traceFlags.equals(other.getTraceFlags()) && traceState.equals(other.getTraceState())
        && remote == other.isRemote() && valid == other.isValid();
  }
  @Override public int hashCode() { return Objects.hash(traceId, spanId, traceFlags, traceState, remote, valid); }
  @Override public String toString() { return "ImmutableSpanContext{traceId=" + traceId + ", spanId=" + spanId + "}"; }
}
JAVA
cat > api/io/opentelemetry/api/trace/AutoValue_ArrayBasedTraceState.java <<'JAVA'
package io.opentelemetry.api.trace;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
final class AutoValue_ArrayBasedTraceState extends ArrayBasedTraceState {
  private final List<String> entries;
  AutoValue_ArrayBasedTraceState(List<String> entries) {
    this.entries = Collections.unmodifiableList(new ArrayList<>(entries));
  }
  @Override List<String> getEntries() { return entries; }
  @Override public boolean equals(Object o) {
    return o instanceof ArrayBasedTraceState && entries.equals(((ArrayBasedTraceState) o).getEntries());
  }
  @Override public int hashCode() { return entries.hashCode(); }
  @Override public String toString() { return entries.toString(); }
}
JAVA
for spec in 'opentelemetry-context context %{version} io.opentelemetry' 'opentelemetry-api api %{version} io.opentelemetry' 'opentelemetry-semconv semconv 1.29.0-alpha io.opentelemetry.semconv'; do
    set -- $spec
    cat > "$1.pom" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>$4</groupId><artifactId>$1</artifactId><version>$3</version><packaging>jar</packaging></project>
POM
done
python3 - <<'PY'
p='opentelemetry-api.pom'
s=open(p).read()
s=s.replace('</project>','<dependencies><dependency><groupId>io.opentelemetry</groupId><artifactId>opentelemetry-context</artifactId><version>%{version}</version></dependency></dependencies></project>')
open(p,'w').write(s)
p='opentelemetry-semconv.pom'
s=open(p).read()
s=s.replace('</project>','<dependencies><dependency><groupId>io.opentelemetry</groupId><artifactId>opentelemetry-api</artifactId><version>%{version}</version></dependency></dependencies></project>')
open(p,'w').write(s)
PY
%build
jsr305=$(xmvn-resolve com.google.code.findbugs:jsr305)
errorprone=$(xmvn-resolve com.google.errorprone:error_prone_annotations)
cp_annotations="$jsr305:$errorprone"
install -d target context/classes api/classes semconv/classes
find context/io -type f -name '*.java' -print | LC_ALL=C sort > context/sources
javac --release 8 -encoding UTF-8 -cp "$cp_annotations" -d context/classes @context/sources
jar --create --file target/opentelemetry-context.jar -C context/classes .
find api/io -type f -name '*.java' -print | LC_ALL=C sort > api/sources
javac --release 8 -encoding UTF-8 -cp "target/opentelemetry-context.jar:$cp_annotations" -d api/classes @api/sources
jar --create --file target/opentelemetry-api.jar -C api/classes .
find semconv/io -type f -name '*.java' -print | LC_ALL=C sort > semconv/sources
javac --release 8 -encoding UTF-8 -cp "target/opentelemetry-api.jar:target/opentelemetry-context.jar:$cp_annotations" -d semconv/classes @semconv/sources
jar --create --file target/opentelemetry-semconv.jar -C semconv/classes .
%mvn_artifact opentelemetry-context.pom target/opentelemetry-context.jar
%mvn_artifact opentelemetry-api.pom target/opentelemetry-api.jar
%mvn_artifact opentelemetry-semconv.pom target/opentelemetry-semconv.jar
%install
%mvn_install
%check
jar tf target/opentelemetry-api.jar | grep -Fx 'io/opentelemetry/api/trace/Span.class'
jar tf target/opentelemetry-semconv.jar | grep -F 'io/opentelemetry/semconv/'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
