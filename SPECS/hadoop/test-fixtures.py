# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

"""Keep the Hadoop test JARs available without starting integration test suites."""

from pathlib import Path
from lxml import etree


# Fixtures are shared between Hadoop, HBase, Hive and Spark. Only isolated
# tests that require their own server or an external cloud account differ.
SUITES = {
    "hadoop-auth": (
        "apacheds-core apacheds-protocol-ldap apacheds-ldif-partition "
        "api-ldap-codec-core api-ldap-model apacheds-server-integ apacheds-core-integ",
        "TestLdapAuthenticationHandler TestMultiSchemeAuthenticationHandler",
    ),
    "hadoop-common": (
        "ftpserver-core sshd-core sshd-sftp mockwebserver3-junit5 kotlin-stdlib-jdk8 wildfly-openssl",
        "FtpTestServer TestFTPFileSystem SFTPContract TestSFTPFileSystem TestSFTPContractSeek TestHttpFileSystem",
    ),
    "hadoop-cos": (
        "tencentcloud-sdk-java",
        "DynamicTemporaryCosnCredentialsProvider TestCosCredentials TestCosNContractDynamicToken",
    ),
    "hadoop-hdfs-client": (
        "mockserver-netty",
        "TestClientCredentialTimeBasedTokenRefresher TestRefreshTokenTimeBasedTokenRefresher TestWebHDFSOAuth2",
    ),
    "hadoop-yarn-applications-catalog-webapp": (
        "solr-core solr-test-framework jersey-media-json-jackson",
        "EmbeddedSolrServerFactory TestAppCatalogSolrClient",
    ),
    "hadoop-azure-datalake": ("minimal-json", ""),
    "hadoop-hdfs-httpfs": ("kotlin-stdlib-jdk8", ""),
    "hadoop-mapreduce-client-app": ("system-rules", ""),
    "hadoop-yarn-server-resourcemanager": ("system-rules", ""),
}


def element(parent, tag, text=None):
    node = etree.SubElement(parent, "{http://maven.apache.org/POM/4.0.0}" + tag)
    node.text = text
    return node


def profile(profiles, name, condition):
    node = element(profiles, "profile")
    element(node, "id", name)
    prop = element(element(node, "activation"), "property")
    element(prop, "name", "skipTests")
    element(prop, "value", condition)
    return node


def configure(path, libraries, classes):
    document = etree.parse(path)
    root = document.getroot()
    profiles = root.find("{*}profiles")
    if profiles is None:
        profiles = element(root, "profiles")
    tests = profile(profiles, "integration-test-dependencies", "!true")
    dependencies = element(tests, "dependencies")
    pending = set(libraries.split())
    for dependency in root.findall("{*}dependencies/{*}dependency"):
        artifact = dependency.findtext("{*}artifactId")
        if artifact in pending and dependency.findtext("{*}scope") == "test":
            dependencies.append(dependency)
            pending.remove(artifact)
    if pending:
        raise ValueError(f"{path} lacks test dependencies {sorted(pending)}")
    if classes:
        fixtures = profile(profiles, "test-fixtures", "true")
        plugins = element(element(fixtures, "build"), "plugins")
        plugin = element(plugins, "plugin")
        element(plugin, "artifactId", "maven-compiler-plugin")
        excludes = element(element(plugin, "configuration"), "testExcludes")
        for name in classes.split():
            element(excludes, "testExclude", "**/" + name + ".java")
    document.write(path, encoding="UTF-8", xml_declaration=True)


for module, arguments in SUITES.items():
    pom, = [p for p in Path.cwd().rglob(module + "/pom.xml") if "src" not in p.relative_to(Path.cwd()).parts]
    configure(pom, *arguments)
