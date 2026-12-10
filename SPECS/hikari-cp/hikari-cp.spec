# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           hikari-cp
Version:        4.0.3
Release:        %autorelease
Summary:        High-performance JDBC connection pool
License:        Apache-2.0
URL:            https://github.com/brettwooldridge/HikariCP
VCS:            git:https://github.com/brettwooldridge/HikariCP.git
#!RemoteAsset:  sha256:671c75a139a1661bd82f6e178031cd67008752291dd39d658a3aefb793854405
Source0:        %{maven_central_mirror}/com/zaxxer/HikariCP/%{version}/HikariCP-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.javassist:javassist)

%description
HikariCP is a JDBC connection pool used by the Hive metastore. Built-in
DropWizard, Micrometer, Prometheus, and Hibernate integrations are omitted
because Hive uses HikariCP only as a JDBC connection pool. The public custom
MetricsTrackerFactory extension point remains available. The upstream source
archive contains compiled class files; this package compiles only the bundled
Java sources and does not reuse those class files.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -rf com/zaxxer/hikari/hibernate \
    com/zaxxer/hikari/metrics/dropwizard \
    com/zaxxer/hikari/metrics/micrometer \
    com/zaxxer/hikari/metrics/prometheus
python3 - <<'PYHIKARI'
from pathlib import Path
p = Path('com/zaxxer/hikari/HikariConfig.java')
s = p.read_text()
s = s.replace('import com.codahale.metrics.health.HealthCheckRegistry;\n', '')
old = '''         if (!(healthCheckRegistry instanceof HealthCheckRegistry)) {
            throw new IllegalArgumentException("Class must be an instance of com.codahale.metrics.health.HealthCheckRegistry");
         }
'''
new = '''         throw new UnsupportedOperationException("Built-in DropWizard health checks are not available in this build");
'''
assert old in s, 'HikariConfig health check anchor not found'
p.write_text(s.replace(old, new, 1))

p = Path('com/zaxxer/hikari/pool/HikariPool.java')
s = p.read_text()
for line in [
    'import com.codahale.metrics.MetricRegistry;\n',
    'import com.codahale.metrics.health.HealthCheckRegistry;\n',
    'import com.zaxxer.hikari.metrics.dropwizard.CodahaleHealthChecker;\n',
    'import com.zaxxer.hikari.metrics.dropwizard.CodahaleMetricsTrackerFactory;\n',
    'import com.zaxxer.hikari.metrics.micrometer.MicrometerMetricsTrackerFactory;\n',
    'import io.micrometer.core.instrument.MeterRegistry;\n',
]:
    s = s.replace(line, '')
old = '''      if (metricRegistry != null && safeIsAssignableFrom(metricRegistry, "com.codahale.metrics.MetricRegistry")) {
         setMetricsTrackerFactory(new CodahaleMetricsTrackerFactory((MetricRegistry) metricRegistry));
      }
      else if (metricRegistry != null && safeIsAssignableFrom(metricRegistry, "io.micrometer.core.instrument.MeterRegistry")) {
         setMetricsTrackerFactory(new MicrometerMetricsTrackerFactory((MeterRegistry) metricRegistry));
      }
      else {
         setMetricsTrackerFactory(null);
      }
'''
new = '''      if (metricRegistry != null) {
         throw new UnsupportedOperationException("Built-in metrics registries are not available in this build");
      }
      setMetricsTrackerFactory(null);
'''
assert old in s, 'HikariPool metric registry anchor not found'
s = s.replace(old, new, 1)
old = '''      if (healthCheckRegistry != null) {
         CodahaleHealthChecker.registerHealthChecks(this, config, (HealthCheckRegistry) healthCheckRegistry);
      }
'''
new = '''      if (healthCheckRegistry != null) {
         throw new UnsupportedOperationException("Built-in DropWizard health checks are not available in this build");
      }
'''
assert old in s, 'HikariPool health check anchor not found'
s = s.replace(old, new, 1)
assert 'com.codahale' not in s and 'micrometer' not in s
p.write_text(s)
PYHIKARI
cat > HikariCP.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.zaxxer</groupId><artifactId>HikariCP</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency><dependency><groupId>org.javassist</groupId><artifactId>javassist</artifactId><version>3.30.2.GA</version><optional>true</optional></dependency></dependencies></project>
POM
%mvn_artifact HikariCP.pom target/HikariCP.jar

%build
install -d target/classes
cp="$(xmvn-resolve org.slf4j:slf4j-api):$(xmvn-resolve org.javassist:javassist)"
find com -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -cp "$cp" -d target/classes @target/sources
jar --create --file target/HikariCP.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/HikariCP.jar | grep -Fx 'com/zaxxer/hikari/HikariDataSource.class'
! jar tf target/HikariCP.jar | grep -F 'com/zaxxer/hikari/metrics/dropwizard/'
slf4j=$(xmvn-resolve org.slf4j:slf4j-api)
cat > TestHikari.java <<'JAVA'
import com.zaxxer.hikari.HikariConfig;
public class TestHikari {
  public static void main(String[] args) {
    HikariConfig config = new HikariConfig();
    config.setPoolName("smoke");
    config.setMaximumPoolSize(1);
    if (!"smoke".equals(config.getPoolName()) || config.getMaximumPoolSize() != 1) {
      throw new AssertionError("HikariCP configuration smoke test failed");
    }
  }
}
JAVA
javac -cp "target/HikariCP.jar:$slf4j" TestHikari.java
java -cp "target/HikariCP.jar:$slf4j:." TestHikari

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
