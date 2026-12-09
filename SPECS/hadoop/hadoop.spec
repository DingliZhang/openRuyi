# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home   %{_libexecdir}/hadoop
%global java_home     %{_libdir}/jvm/java-25-openjdk
%global protobuf_home %{_libdir}/protobuf25

%global __provides_exclude_from ^%{hadoop_home}/lib/native/
%global __requires_exclude ^lib(hadoop|hdfs|hdfspp|nativetask)\\.so.*$

Name:           hadoop
Version:        3.5.0
Release:        %autorelease
Summary:        Distributed storage and data processing framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz

# Downstream: use the packaged GoogleTest for the offline libhdfspp build.
Patch2000:      2000-use-system-googletest.patch
# Downstream: exclude test fixtures from the distribution assemblies.
Patch2001:      2001-skip-test-fixtures-in-assemblies.patch

BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  grpc-java-protoc-plugin
BuildRequires:  gtest-devel
BuildRequires:  java-25-openjdk
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-devel
BuildRequires:  python3
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cyrus-sasl-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin:1.11.4)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

BuildRequires:  mvn(org.apache.commons:commons-configuration2)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(net.jodah:failsafe)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.kerby:kerb-core)
BuildRequires:  mvn(org.apache.kerby:kerb-util)
BuildRequires:  mvn(at.yawk.lz4:lz4-java)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util-ajax) = 9.4.58.v20250814
BuildRequires:  mvn(commons-daemon:commons-daemon) = 1.0.13
BuildRequires:  mvn(org.fusesource.leveldbjni:leveldbjni-all) = 1.8
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations) = 4.9.3
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-common) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-client) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.core:jersey-server) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet) = 2.46
BuildRequires:  mvn(org.glassfish.jersey.containers:jersey-container-servlet-core) = 2.46
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-servlet) = 9.4.58.v20250814
BuildRequires:  mvn(org.eclipse.jetty:jetty-webapp) = 9.4.58.v20250814
BuildRequires:  mvn(io.netty:netty-handler) = 4.2.7.Final
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 4.0.4
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
Requires:       java-25-openjdk-headless

%description
Apache Hadoop provides the Hadoop Distributed File System (HDFS), the YARN
resource manager, and the MapReduce processing framework. It includes command
line clients and the native compression and filesystem libraries.

%prep
%autosetup -n hadoop-%{version}-src -p1
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :license-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_xpath_set pom:properties/pom:maven-remote-resources-plugin.version 3.1.0
%pom_xpath_set pom:properties/pom:avro.version 1.11.4 hadoop-project/pom.xml
python3 - <<'PYEOF'
# HDFS only needs the annotations artifact, not the complete legacy FindBugs
# distribution.
p = 'hadoop-hdfs-project/hadoop-hdfs/pom.xml'
s = open(p).read()
s = s.replace('<groupId>com.google.code.findbugs</groupId>\n      <artifactId>findbugs</artifactId>\n      <version>3.0.1</version>', '<groupId>com.github.spotbugs</groupId>\n      <artifactId>spotbugs-annotations</artifactId>\n      <version>4.9.3</version>')
open(p, 'w').write(s)
PYEOF
cp -a hadoop-common-project/hadoop-common/src/main/proto2-generated/. hadoop-common-project/hadoop-common/src/main/java/
sed -i -e 's|<reload4j.version>1.2.22</reload4j.version>|<reload4j.version>1.2.25</reload4j.version>|' hadoop-project/pom.xml
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :build-helper-maven-plugin
%pom_remove_dep -r io.github.zhtttylz:jdiff
%pom_remove_dep -r org.xerial.snappy:snappy-java
%pom_remove_dep -r com.nimbusds:nimbus-jose-jwt
%pom_remove_dep -r org.apache.zookeeper:zookeeper
%pom_remove_dep -r org.apache.curator:curator-client
%pom_remove_dep -r org.apache.curator:curator-framework
%pom_remove_dep -r org.apache.curator:curator-recipes
%pom_remove_dep -r io.dropwizard.metrics:metrics-core
%pom_remove_dep -r org.ehcache:ehcache
%pom_remove_dep -r com.github.ben-manes.caffeine:caffeine
%pom_remove_dep -r com.zaxxer:HikariCP
%pom_remove_dep -r com.microsoft.sqlserver:mssql-jdbc
%pom_remove_dep -r javax.cache:cache-api
%pom_remove_dep -r jakarta.activation:jakarta.activation-api
%pom_remove_dep -r org.glassfish.jaxb:jaxb-runtime
%pom_remove_dep -r org.eclipse.jetty.websocket:websocket-client
%pom_remove_dep -r org.glassfish.jersey.inject:jersey-hk2
%pom_remove_dep -r io.netty:netty-transport-native-epoll
%pom_remove_dep -r dnsjava:dnsjava
%pom_remove_dep -r org.wildfly.openssl:wildfly-openssl
%pom_remove_dep -r org.wildfly.openssl:wildfly-openssl-java
%pom_remove_dep -r org.slf4j:slf4j-reload4j
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/server/JWTRedirectAuthenticationHandler.java
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/util/ZKSignerSecretProvider.java
rm -f hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/util/ZookeeperClient.java
python3 - <<'PATCH_SECURITY'
p = 'hadoop-common-project/hadoop-common/src/main/java/org/apache/hadoop/security/SecurityUtil.java'
s = open(p).read()
s = s.replace('import org.xbill.DNS.Name;\nimport org.xbill.DNS.ResolverConfig;\n', '')
s = s.replace('''    {
      ResolverConfig resolverConfig = ResolverConfig.getCurrentConfig();
      for (Name name : resolverConfig.searchPath()) {
        searchDomains.add(name.toString());
      }
    }
''', '''    {
      try {
        for (String line : java.nio.file.Files.readAllLines(
            java.nio.file.Paths.get("/etc/resolv.conf"))) {
          String[] fields = line.trim().split("\\s+");
          if (fields.length > 1 && "search".equals(fields[0])) {
            for (int i = 1; i < fields.length; i++) {
              searchDomains.add(fields[i]);
            }
          } else if (fields.length > 1 && "domain".equals(fields[0])) {
            searchDomains.add(fields[1]);
          }
        }
      } catch (IOException ignored) {
        // Use exact-name resolution when the resolver configuration is absent.
      }
    }
''')
open(p, 'w').write(s)

p = 'hadoop-common-project/hadoop-common/src/main/java/org/apache/hadoop/security/ssl/DelegatingSSLSocketFactory.java'
s = open(p).read()
start = s.index('  private void bindToOpenSSLProvider()')
end = s.index('\n  public String getProviderName()', start)
s = s[:start] + '''  private void bindToOpenSSLProvider()
      throws NoSuchAlgorithmException {
    throw new NoSuchAlgorithmException(
        "The optional WildFly OpenSSL provider is not available");
  }
''' + s[end:]
open(p, 'w').write(s)
PATCH_SECURITY
python3 - <<'PATCH_CLIENT_SERVER'
base = 'hadoop-common-project/hadoop-common/src/main/java/org/apache/hadoop'
import os
for path in [
    base + '/oncrpc',
    base + '/portmap',
    base + '/ha/ActiveStandbyElector.java',
    base + '/ha/ZKFailoverController.java',
    base + '/ha/ZKFCRpcServer.java',
    base + '/util/curator',
    base + '/util/ZKUtil.java',
    base + '/io/compress/snappy',
    base + '/io/compress/SnappyCodec.java',
    base + '/security/token/delegation/ZKDelegationTokenSecretManager.java',
]:
    if os.path.isdir(path):
        import shutil
        shutil.rmtree(path)
    elif os.path.exists(path):
        os.unlink(path)

httpdir = base + '/http'
if False and os.path.isdir(httpdir):
    import shutil
    for root, dirs, files in os.walk(httpdir, topdown=False):
        for name in files:
            if os.path.relpath(os.path.join(root, name), httpdir) != 'HttpConfig.java':
                os.unlink(os.path.join(root, name))
        for name in dirs:
            path = os.path.join(root, name)
            if os.path.isdir(path) and not os.listdir(path):
                os.rmdir(path)

p = base + '/fs/CommonConfigurationKeys.java'
s = open(p).read()
open(p, 'w').write(s)

p = base + '/ipc/Server.java'
s = open(p).read()
open(p, 'w').write(s)

p = base + '/security/SecurityUtil.java'
s = open(p).read()
for line in [
    'import org.apache.hadoop.util.ZKUtil;\n',
    'import org.apache.zookeeper.client.ZKClientConfig;\n',
    'import org.apache.zookeeper.common.ClientX509Util;\n',
]:
    s = s.replace(line, '')
start = s.index('  /**\n   * Utility method to fetch ZK auth info')
end = s.index('  public static void validateSslConfiguration', start)
s = s[:start] + s[end:]
start = s.index('  /**\n   * Configure ZooKeeper Client with SSL/TLS connection.')
end = s.index('  /**\n   * Helper class to contain the Truststore/Keystore paths', start)
s = s[:start] + s[end:]
open(p, 'w').write(s)

p = base + '/security/token/delegation/web/DelegationTokenManager.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.security.token.delegation.ZKDelegationTokenSecretManager;\n', '')
start = s.index('  private static class ZKSecretManager')
end = s.index('  private AbstractDelegationTokenSecretManager secretManager', start)
s = s[:start] + s[end:]
s = s.replace('''    if (conf.getBoolean(ENABLE_ZK_KEY, false)) {
      this.secretManager = new ZKSecretManager(conf, tokenKind);
    } else {
      this.secretManager = new DelegationTokenSecretManager(conf, tokenKind);
    }
''', '''    if (conf.getBoolean(ENABLE_ZK_KEY, false)) {
      throw new UnsupportedOperationException(
          "ZooKeeper delegation token storage is not available");
    }
    this.secretManager = new DelegationTokenSecretManager(conf, tokenKind);
''')
open(p, 'w').write(s)
p = base + '/security/token/delegation/web/DelegationTokenAuthenticationFilter.java'
s = open(p).read()
s = s.replace('import org.apache.curator.framework.CuratorFramework;\n', '')
s = s.replace('import org.apache.hadoop.security.authentication.util.ZKSignerSecretProvider;\n', '')
s = s.replace('import org.apache.hadoop.security.token.delegation.ZKDelegationTokenSecretManager;\n', '')
start = s.index('  @Override\n  protected void initializeAuthHandler')
end = s.index('  protected void setHandlerAuthMethod', start)
s = s[:start] + s[end:]
open(p, 'w').write(s)

p = base + '/util/StringUtils.java'
s = open(p).read()
s = s.replace('import org.apache.log4j.LogManager;\n', '')
s = s.replace('          LogManager.shutdown();\n', '')
open(p, 'w').write(s)
# ZooKeeper failover control is outside this bootstrap.  The HDFS web
# exception mapper otherwise needs only the HK2 MultiException type; dropping
# that special case keeps the mapper independent of the HK2 injection closure.
p = 'hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/tools/DFSZKFailoverController.java'
if os.path.exists(p):
    os.unlink(p)
p = 'hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/tools/NNHAServiceTarget.java'
s = open(p).read()
s = s.replace('    if (autoFailoverEnabled) {\n      int port = DFSZKFailoverController.getZkfcPort(targetConf);\n      if (port != 0) {\n        setZkfcPort(port);\n      }\n    }\n', '')
open(p, 'w').write(s)

p = 'hadoop-hdfs-project/hadoop-hdfs/src/main/java/org/apache/hadoop/hdfs/web/resources/ExceptionHandler.java'
s = open(p).read()
s = s.replace('import org.glassfish.hk2.api.MultiException;\n', '')
s = s.replace('    if(e instanceof MultiException) {\n      e = toCause(e);\n    }\n', '')
s = s.replace('    } else if (e instanceof MultiException) {\n      s = Response.Status.FORBIDDEN;\n', '')
open(p, 'w').write(s)

p = 'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-api/src/main/java/org/apache/hadoop/yarn/conf/YarnConfiguration.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.ha.ActiveStandbyElector;\n', '')
s = s.replace('{@link ActiveStandbyElector}', 'the ZooKeeper active-standby elector')
open(p, 'w').write(s)

# The reduced client reactor does not include the YARN web application
# framework or remote timeline REST clients.  Keep the public timeline client
# interfaces, but make their remote implementation factories fail explicitly.
import shutil
yarnbase = 'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-common/src/main/java/org/apache/hadoop/yarn'
webapp = yarnbase + '/webapp'
if os.path.isdir(webapp):
    keep = {
        os.path.join(webapp, 'dao', 'ConfInfo.java'),
        os.path.join(webapp, 'dao', 'QueueConfigInfo.java'),
        os.path.join(webapp, 'dao', 'SchedConfUpdateInfo.java'),
        os.path.join(webapp, 'util', 'YarnWebServiceUtils.java'),
    }
    for root, dirs, files in os.walk(webapp, topdown=False):
        for name in files:
            path = os.path.join(root, name)
            if path not in keep:
                os.unlink(path)
        for name in dirs:
            path = os.path.join(root, name)
            if os.path.isdir(path) and not os.listdir(path):
                os.rmdir(path)
os.makedirs(os.path.join(webapp, 'util'), exist_ok=True)
with open(os.path.join(webapp, 'util', 'WebServiceClient.java'), 'w') as f:
    f.write('''package org.apache.hadoop.yarn.webapp.util;

import javax.ws.rs.client.Client;
import javax.ws.rs.client.ClientBuilder;
import org.apache.hadoop.conf.Configuration;

/** Reduced web service client factory for the client-only build. */
public class WebServiceClient {
  private static volatile WebServiceClient instance;

  public static void initialize(Configuration conf) {
    instance = new WebServiceClient();
  }

  public static WebServiceClient getWebServiceClient() {
    return instance;
  }

  public Client createClient() {
    return ClientBuilder.newClient();
  }

  public static synchronized void destroy() {
    instance = null;
  }
}
''')
with open(os.path.join(webapp, 'util', 'WebAppUtils.java'), 'w') as f:
    f.write('''package org.apache.hadoop.yarn.webapp.util;

import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.UnknownHostException;
import java.util.ArrayList;
import java.util.List;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.http.HttpConfig.Policy;
import org.apache.hadoop.net.NetUtils;
import org.apache.hadoop.yarn.conf.HAUtil;
import org.apache.hadoop.yarn.conf.YarnConfiguration;

/** Reduced URL helpers needed by YARN command-line clients. */
public final class WebAppUtils {
  private WebAppUtils() {
  }

  @FunctionalInterface
  public interface ThrowingBiFunction<T, U, R> {
    R apply(T t, U u) throws Exception;
  }

  public static <T, R> R execOnActiveRM(Configuration conf,
      ThrowingBiFunction<String, T, R> func, T arg) throws Exception {
    return func.apply(getRMWebAppURLWithScheme(conf), arg);
  }

  public static String getRMWebAppURLWithoutScheme(Configuration conf,
      boolean isHAEnabled, int haIdIndex) {
    YarnConfiguration yarnConfig = new YarnConfiguration(conf);
    if (isHAEnabled) {
      String rmId = yarnConfig.get(YarnConfiguration.RM_HA_ID);
      if (rmId == null || rmId.isEmpty()) {
        List<String> rmIds = new ArrayList<>(HAUtil.getRMHAIds(conf));
        if (!rmIds.isEmpty()) {
          yarnConfig.set(YarnConfiguration.RM_HA_ID, rmIds.get(haIdIndex));
        }
      }
      return HAUtil.getConfValueForRMInstance(
          YarnConfiguration.useHttps(yarnConfig)
              ? YarnConfiguration.RM_WEBAPP_HTTPS_ADDRESS
              : YarnConfiguration.RM_WEBAPP_ADDRESS,
          yarnConfig);
    }
    return YarnConfiguration.useHttps(yarnConfig)
        ? yarnConfig.get(YarnConfiguration.RM_WEBAPP_HTTPS_ADDRESS,
            YarnConfiguration.DEFAULT_RM_WEBAPP_HTTPS_ADDRESS)
        : yarnConfig.get(YarnConfiguration.RM_WEBAPP_ADDRESS,
            YarnConfiguration.DEFAULT_RM_WEBAPP_ADDRESS);
  }

  public static String getRMWebAppURLWithScheme(Configuration conf,
      int haIdIndex) {
    return getHttpSchemePrefix(conf) + getRMWebAppURLWithoutScheme(
        conf, HAUtil.isHAEnabled(conf), haIdIndex);
  }

  public static String getRMWebAppURLWithScheme(Configuration conf) {
    return getRMWebAppURLWithScheme(conf, 0);
  }

  public static String getAHSWebAppURLWithoutScheme(Configuration conf) {
    return YarnConfiguration.useHttps(conf)
        ? conf.get(YarnConfiguration.TIMELINE_SERVICE_WEBAPP_HTTPS_ADDRESS,
            YarnConfiguration.DEFAULT_TIMELINE_SERVICE_WEBAPP_HTTPS_ADDRESS)
        : conf.get(YarnConfiguration.TIMELINE_SERVICE_WEBAPP_ADDRESS,
            YarnConfiguration.DEFAULT_TIMELINE_SERVICE_WEBAPP_ADDRESS);
  }

  public static String getTimelineReaderWebAppURLWithoutScheme(
      Configuration conf) {
    return YarnConfiguration.useHttps(conf)
        ? conf.get(YarnConfiguration.TIMELINE_SERVICE_READER_WEBAPP_HTTPS_ADDRESS,
            YarnConfiguration.DEFAULT_TIMELINE_SERVICE_READER_WEBAPP_HTTPS_ADDRESS)
        : conf.get(YarnConfiguration.TIMELINE_SERVICE_READER_WEBAPP_ADDRESS,
            YarnConfiguration.DEFAULT_TIMELINE_SERVICE_READER_WEBAPP_ADDRESS);
  }

  public static String getResolvedRemoteRMWebAppURLWithoutScheme(
      Configuration conf, Policy httpPolicy, String rmId) {
    boolean https = httpPolicy == Policy.HTTPS_ONLY;
    String key = https ? YarnConfiguration.RM_WEBAPP_HTTPS_ADDRESS
        : YarnConfiguration.RM_WEBAPP_ADDRESS;
    if (rmId != null) {
      key = HAUtil.addSuffix(key, rmId);
    }
    InetSocketAddress address = conf.getSocketAddr(key,
        https ? YarnConfiguration.DEFAULT_RM_WEBAPP_HTTPS_ADDRESS
            : YarnConfiguration.DEFAULT_RM_WEBAPP_ADDRESS,
        https ? YarnConfiguration.DEFAULT_RM_WEBAPP_HTTPS_PORT
            : YarnConfiguration.DEFAULT_RM_WEBAPP_PORT);
    return getResolvedAddress(address);
  }

  public static String getResolvedAddress(InetSocketAddress address) {
    address = NetUtils.getConnectAddress(address);
    InetAddress resolved = address.getAddress();
    String host = address.getHostName();
    if (resolved == null || resolved.isAnyLocalAddress()
        || resolved.isLoopbackAddress()) {
      try {
        host = InetAddress.getLocalHost().getCanonicalHostName();
      } catch (UnknownHostException e) {
        // Keep the configured host name.
      }
    } else {
      host = resolved.getCanonicalHostName();
    }
    return host + ":" + address.getPort();
  }

  public static String getHttpSchemePrefix(Configuration conf) {
    return YarnConfiguration.useHttps(conf) ? "https://" : "http://";
  }
}
''')
for rel in [
    'client/api/impl/TimelineClientImpl.java',
    'client/api/impl/TimelineV2ClientImpl.java',
    'client/api/impl/TimelineConnector.java',
    'client/api/impl/TimelineReaderClientImpl.java',
    'logaggregation/LogAggregationWebUtils.java',
    'logaggregation/filecontroller/LogAggregationHtmlBlock.java',
    'logaggregation/filecontroller/ifile/IndexedFileAggregatedLogsBlock.java',
    'logaggregation/filecontroller/tfile/TFileAggregatedLogsBlock.java',
]:
    path = yarnbase + '/' + rel
    if os.path.exists(path):
        os.unlink(path)

p = yarnbase + '/client/api/TimelineClient.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.client.api.impl.TimelineClientImpl;\n', '')
s = s.replace('''  public static TimelineClient createTimelineClient() {
    TimelineClient client = new TimelineClientImpl();
    return client;
  }
''','''  public static TimelineClient createTimelineClient() {
    throw new UnsupportedOperationException(
        "The remote timeline client is not part of the reduced client libraries");
  }
''')
open(p, 'w').write(s)

p = yarnbase + '/client/api/TimelineV2Client.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.client.api.impl.TimelineV2ClientImpl;\n', '')
s = s.replace('''  public static TimelineV2Client createTimelineClient(ApplicationId appId) {
    TimelineV2Client client = new TimelineV2ClientImpl(appId);
    return client;
  }
''','''  public static TimelineV2Client createTimelineClient(ApplicationId appId) {
    throw new UnsupportedOperationException(
        "The remote timeline client is not part of the reduced client libraries");
  }
''')
open(p, 'w').write(s)

p = yarnbase + '/client/api/TimelineReaderClient.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.client.api.impl.TimelineReaderClientImpl;\n', '')
s = s.replace('''  public static TimelineReaderClient createTimelineReaderClient() {
    return new TimelineReaderClientImpl();
  }
''','''  public static TimelineReaderClient createTimelineReaderClient() {
    throw new UnsupportedOperationException(
        "The remote timeline reader client is not part of the reduced client libraries");
  }
''')
open(p, 'w').write(s)

p = yarnbase + '/logaggregation/filecontroller/LogAggregationFileController.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.webapp.View.ViewContext;\n', '')
s = s.replace('import org.apache.hadoop.yarn.webapp.view.HtmlBlock.Block;\n', '')
s = s.replace('''  /**
   * Render Aggregated Logs block.
   * @param html the html
   * @param context the ViewContext
   */
  public abstract void renderAggregatedLogsBlock(Block html,
      ViewContext context);

''','')
open(p, 'w').write(s)

p = yarnbase + '/logaggregation/filecontroller/tfile/LogAggregationTFileController.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.webapp.View.ViewContext;\n', '')
s = s.replace('import org.apache.hadoop.yarn.webapp.view.HtmlBlock.Block;\n', '')
s = s.replace('''  @Override
  public void renderAggregatedLogsBlock(Block html, ViewContext context) {
    TFileAggregatedLogsBlock block = new TFileAggregatedLogsBlock(
        context, conf, remoteRootLogDir, remoteRootLogDirSuffix);
    block.render(html);
  }

''','')
open(p, 'w').write(s)

p = yarnbase + '/logaggregation/filecontroller/ifile/LogAggregationIndexedFileController.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.webapp.View.ViewContext;\n', '')
s = s.replace('import org.apache.hadoop.yarn.webapp.view.HtmlBlock.Block;\n', '')
s = s.replace('''  @Override
  public void renderAggregatedLogsBlock(Block html, ViewContext context) {
    IndexedFileAggregatedLogsBlock block = new IndexedFileAggregatedLogsBlock(
        context, this.conf, this);
    block.render(html);
  }

''','')
open(p, 'w').write(s)

p = yarnbase + '/logaggregation/LogToolUtils.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.yarn.webapp.util.WebAppUtils;\n', 'import org.apache.hadoop.yarn.conf.YarnConfiguration;\n')
s = s.replace('WebAppUtils.getHttpSchemePrefix(conf)', '(YarnConfiguration.useHttps(conf) ? "https://" : "http://")')
open(p, 'w').write(s)

# TimelineUtils only needs Jackson mapper configuration, not the JAX-RS
# provider class from the server web application framework.
p = yarnbase + '/util/timeline/TimelineUtils.java'
s = open(p).read()
s = s.replace('import com.fasterxml.jackson.databind.JsonMappingException;\n',
    'import com.fasterxml.jackson.annotation.JsonInclude;\n'
    'import com.fasterxml.jackson.databind.JsonMappingException;\n')
s = s.replace('import com.fasterxml.jackson.databind.ObjectMapper;\n',
    'import com.fasterxml.jackson.databind.ObjectMapper;\n'
    'import com.fasterxml.jackson.databind.type.TypeFactory;\n'
    'import com.fasterxml.jackson.module.jaxb.JaxbAnnotationIntrospector;\n')
s = s.replace('import org.apache.hadoop.yarn.webapp.YarnJacksonJaxbJsonProvider;\n', '')
s = s.replace('YarnJacksonJaxbJsonProvider.configObjectMapper(mapper);',
    'mapper.setAnnotationIntrospector(\n'
    '        new JaxbAnnotationIntrospector(TypeFactory.defaultInstance()));\n'
    '    mapper.setSerializationInclusion(JsonInclude.Include.NON_NULL);')
open(p, 'w').write(s)

# Container shell uses a server-side websocket endpoint and JLine.  It is not
# needed by the reduced client libraries.
yarnclient = 'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-client/src/main/java/org/apache/hadoop/yarn/client'
path = yarnclient + '/api/ContainerShellWebSocket.java'
if os.path.exists(path):
    os.unlink(path)
p = yarnclient + '/api/impl/YarnClientImpl.java'
s = open(p).read()
for line in [
    'import java.net.URI;\n',
    'import java.util.concurrent.Future;\n',
    'import org.apache.hadoop.yarn.client.api.ContainerShellWebSocket;\n',
    'import org.eclipse.jetty.websocket.api.Session;\n',
    'import org.eclipse.jetty.websocket.api.WebSocketException;\n',
    'import org.eclipse.jetty.websocket.client.ClientUpgradeRequest;\n',
    'import org.eclipse.jetty.websocket.client.WebSocketClient;\n',
]:
    s = s.replace(line, '')
start = s.index('  @Override\n  public void shellToContainer(')
assert s.rstrip().endswith('}')
s = s[:start] + '''  @Override
  public void shellToContainer(ContainerId containerId,
      ShellContainerCommand command) throws IOException {
    throw new UnsupportedOperationException(
        "Container shell websocket support is not part of the reduced client libraries");
  }
}
'''
open(p, 'w').write(s)

# Some optional dependencies occur both in dependency management and in
# versionless module declarations.  Remove the complete dependency elements;
# pom_editor's recursive removal leaves those versionless references behind.
import re
def remove_maven_dependency(group, artifact):
    pattern = re.compile(
        r'(?ms)^\s*<dependency>\s*<groupId>' + re.escape(group) +
        r'</groupId>\s*<artifactId>' + re.escape(artifact) +
        r'</artifactId>.*?</dependency>\s*')
    for root, dirs, files in os.walk('.'):
        if 'pom.xml' not in files:
            continue
        path = os.path.join(root, 'pom.xml')
        text = open(path).read()
        updated = pattern.sub('', text)
        if updated != text:
            open(path, 'w').write(updated)
for group, artifact in [
    ('io.dropwizard.metrics', 'metrics-core'),
    ('org.xerial.snappy', 'snappy-java'),
    ('org.eclipse.jetty.websocket', 'websocket-client'),
    ('org.jline', 'jline'),
]:
    remove_maven_dependency(group, artifact)

# SchedConfCLI only needs a JAX-RS client in the reduced client build.  Use
# the standard client builder rather than Jersey-specific connector tuning.
p = yarnclient + '/cli/SchedConfCLI.java'
s = open(p).read()
for line in [
    'import org.glassfish.jersey.client.ClientConfig;\n',
    'import org.glassfish.jersey.client.ClientProperties;\n',
    'import org.glassfish.jersey.client.HttpUrlConnectorProvider;\n',
]:
    s = s.replace(line, '')
start = s.index('  private Client createWebServiceClient(')
end = s.index('\n  @VisibleForTesting', start)
s = s[:start] + '''  private Client createWebServiceClient(SSLFactory clientSslFactory) {
    return ClientBuilder.newClient();
  }
''' + s[end:]
open(p, 'w').write(s)

PATCH_CLIENT_SERVER
python3 - <<'PATCH'
p = 'hadoop-common-project/hadoop-auth/src/main/java/org/apache/hadoop/security/authentication/server/AuthenticationFilter.java'
s = open(p).read()
s = s.replace("""    } else if (\"zookeeper\".equals(name)) {
      provider = new ZKSignerSecretProvider();
      provider.init(config, ctx, validity);
""", """    } else if (\"zookeeper\".equals(name)) {
      throw new UnsupportedOperationException(
          \"The ZooKeeper signer secret provider is not available\");
""")
s = s.replace("""    return clazz != FileSignerSecretProvider.class && clazz !=
        RandomSignerSecretProvider.class && clazz != ZKSignerSecretProvider
        .class;
""", """    return clazz != FileSignerSecretProvider.class &&
        clazz != RandomSignerSecretProvider.class;
""")
open(p, 'w').write(s)
PATCH
rm -rf hadoop-common-project/hadoop-annotations/src/main/java/org/apache/hadoop/classification/tools
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:compilerArgs" hadoop-common-project/hadoop-annotations/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-common-project/hadoop-auth/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-project-dist/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']" hadoop-tools/hadoop-distcp/pom.xml
%pom_xpath_remove "pom:project/pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" hadoop-project/pom.xml
python3 - <<'PATCH_NATIVE_CLIENT'
p = 'hadoop-hdfs-project/hadoop-hdfs-native-client/pom.xml'
s = open(p).read()
s = s.replace('                    <HADOOP_BUILD>1</HADOOP_BUILD>', '                    <HADOOP_BUILD>1</HADOOP_BUILD>\n                    <HDFSPP_LIBRARY_ONLY>1</HDFSPP_LIBRARY_ONLY>')
open(p, 'w').write(s)
PATCH_NATIVE_CLIENT

# The container-storage-interface plugin and the HBase-backed timeline service
# are optional integrations.  Omitting them also avoids the Hadoop/HBase build
# dependency cycle in the initial offline package closure.
python3 - <<'PYEOF'
import os, re
for pom, modules in {
    'pom.xml': ['hadoop-cloud-storage-project'],
    'hadoop-common-project/pom.xml': ['hadoop-nfs', 'hadoop-minikdc', 'hadoop-kms'],
    'hadoop-hdfs-project/pom.xml': ['hadoop-hdfs-native-client', 'hadoop-hdfs-httpfs', 'hadoop-hdfs-nfs'],
    'hadoop-yarn-project/hadoop-yarn/pom.xml': ['hadoop-yarn-csi'],
    'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/pom.xml': [
        'hadoop-yarn-server-timelineservice-hbase',
        'hadoop-yarn-server-timelineservice-hbase-tests',
    ],
}.items():
    text = open(pom).read()
    for module in modules:
        text = re.sub(r'\s*<module>' + re.escape(module) + r'</module>', '', text)
    open(pom, 'w').write(text)
for root, dirs, files in os.walk('.'):
    if 'pom.xml' not in files:
        continue
    path = os.path.join(root, 'pom.xml')
    text = open(path).read()
    updated = re.sub(
        r'(?ms)^\s*<dependency>\s*<groupId>org\.apache\.hbase</groupId>\s*'
        r'<artifactId>hbase-client</artifactId>.*?</dependency>\s*',
        '', text)
    if updated != text:
        open(path, 'w').write(updated)
PYEOF

# Use the system Protobuf 25 compiler for generated Java sources.
%pom_xpath_replace "pom:plugin[pom:groupId='org.xolstice.maven.plugins']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${protoc.path}</protocExecutable>' hadoop-project

# SQL/JCache/Caffeine federation backends are optional YARN federation
# integrations. Keep the Guava-backed cache and memory/Zookeeper-less state
# stores in this bootstrap build, and omit their external database/cache
# dependency closure.
python3 - <<'PATCH_FEDERATION'
import os, re
base = 'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/hadoop-yarn-server-common/src/main/java/org/apache/hadoop/yarn/server/federation'
for path in [
    base + '/cache/FederationJCache.java',
    base + '/cache/FederationCaffeineCache.java',
    base + '/store/impl/SQLFederationStateStore.java',
]:
    if os.path.exists(path):
        os.unlink(path)

p = base + '/store/utils/FederationStateStoreUtils.java'
s = open(p).read()
s = s.replace('import com.zaxxer.hikari.HikariDataSource;\n', '')
s = re.sub(r'(?ms)^  /\*\*\n   \* Sets a specific value for a specific property of\n   \* <code>HikariDataSource</code> SQL connections\..*?^  /\*\*\n   \* Filter HomeSubCluster', '  /**\n   * Filter HomeSubCluster', s)
open(p, 'w').write(s)

p = base + '/utils/FederationStateStoreFacade.java'
s = open(p).read()
s = s.replace('import com.zaxxer.hikari.pool.HikariPool.PoolInitializationException;\n', '')
s = s.replace('    exceptionToPolicyMap.put(PoolInitializationException.class, basePolicy);\n', '')
open(p, 'w').write(s)

p = 'hadoop-yarn-project/hadoop-yarn/hadoop-yarn-api/src/main/java/org/apache/hadoop/yarn/conf/YarnConfiguration.java'
s = open(p).read()
s = s.replace('org.apache.hadoop.yarn.server.federation.cache.FederationJCache',
              'org.apache.hadoop.yarn.server.federation.cache.FederationGuavaCache')
open(p, 'w').write(s)
# cache-api only supplied the JCache retry exception type.
p = base + '/utils/FederationStateStoreFacade.java'
s = open(p).read()
s = s.replace('import javax.cache.integration.CacheLoaderException;\n', '')
s = s.replace('    exceptionToPolicyMap.put(CacheLoaderException.class, basePolicy);\n', '')
open(p, 'w').write(s)

# Reduce hadoop-registry to its client API/types and filesystem-backed
# implementation.  The ZooKeeper/Curator registry server and client binding are
# outside this bootstrap closure.
registry = 'hadoop-common-project/hadoop-registry/src/main/java/org/apache/hadoop/registry'
import shutil
for path in [
    registry + '/cli',
    registry + '/server',
    registry + '/client/impl/zk',
]:
    if os.path.isdir(path):
        shutil.rmtree(path)
for path in [
    registry + '/client/impl/RegistryOperationsClient.java',
    registry + '/client/api/RegistryOperationsFactory.java',
    registry + '/client/api/DNSOperationsFactory.java',
]:
    if os.path.exists(path):
        os.unlink(path)

p = registry + '/client/binding/RegistryPathUtils.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.registry.client.impl.zk.RegistryInternalConstants;\n', '')
s = s.replace('import org.apache.zookeeper.common.PathUtils;\n', '')
s = s.replace('Pattern.compile(RegistryInternalConstants.VALID_PATH_ENTRY_PATTERN);',
              'Pattern.compile("([a-z0-9]|[a-z0-9][a-z0-9\\\\-]*[a-z0-9])");')
start = s.index('  public static String validateZKPath(String path) throws')
end = s.index('\n  /**', start)
s = (s[:start]
     + '  public static String validateZKPath(String path) throws\n'
     + '      InvalidPathnameException {\n'
     + '    if (path == null || path.isEmpty() || !path.startsWith("/")\n'
     + '        || (path.length() > 1 && path.endsWith("/")) || path.contains("//")) {\n'
     + '      throw new InvalidPathnameException(path, "Invalid Path \\"" + path + "\\"");\n'
     + '    }\n'
     + '    return path;\n'
     + '  }\n'
     + s[end:])
open(p, 'w').write(s)

p = registry + '/client/binding/RegistryUtils.java'
s = open(p).read()
s = s.replace('import org.apache.hadoop.registry.client.impl.zk.RegistryInternalConstants;\n', '')
s = s.replace('RegistryInternalConstants.HADOOP_USER_NAME', '"HADOOP_USER_NAME"')
open(p, 'w').write(s)
PATCH_FEDERATION

%build
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

# Use the legacy Protobuf sources shipped by upstream on both architectures.
%mvn_build -j -f -- -P'dist,native,non-x86_64,!x86_64' -Dtar \
    -Dprotobuf.compiler.version=PATH -Drequire.openssl -Drequire.snappy -Drequire.zstd -Dmaven.compiler.release=17

%install
%mvn_install

distribution=hadoop-dist/target/hadoop-%{version}
install -d %{buildroot}%{hadoop_home}/etc %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir}/hadoop
cp -a "$distribution"/{bin,include,lib,libexec,sbin,share} %{buildroot}%{hadoop_home}/
cp -a "$distribution/etc/hadoop/." %{buildroot}%{_sysconfdir}/hadoop/
ln -rs %{buildroot}%{_sysconfdir}/hadoop %{buildroot}%{hadoop_home}/etc/hadoop

find %{buildroot}%{hadoop_home} %{buildroot}%{_sysconfdir}/hadoop \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hadoop_home}/share/hadoop

for command in hadoop hdfs mapred yarn; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
exec %{hadoop_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
distribution="$PWD/hadoop-dist/target/hadoop-%{version}"
"$distribution/bin/hadoop" version > hadoop-version.txt
grep -Fx 'Hadoop %{version}' hadoop-version.txt
test -e "$distribution/lib/native/libhadoop.so"

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/

%changelog
%autochangelog
