# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           flink-shaded
Version:        21.0
Release:        %autorelease
Summary:        Apache Flink shaded dependency artifacts
License:        Apache-2.0
URL:            https://flink.apache.org/
VCS:            git:https://github.com/apache/flink-shaded.git
#!RemoteAsset:  sha256:5ebc3a720cdcdf63ffb8d11c729ca11a1b2b3d1c6abd2297f7128646c2795941
Source0:        https://github.com/apache/flink-shaded/archive/refs/tags/release-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava:33.4.8-jre)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(io.netty:netty-all) = 4.2.7.Final
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations) = 2.21
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-csv) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8) = 2.21.2
BuildRequires:  mvn(ch.randelshofer:fastdoubleparser) = 2.0.1
BuildRequires:  mvn(org.yaml:snakeyaml) = 2.5
BuildRequires:  mvn(org.apache.zookeeper:zookeeper) = 3.8.6
BuildRequires:  mvn(org.apache.zookeeper:zookeeper-jute) = 3.8.6
BuildRequires:  mvn(org.apache.curator:curator-recipes) = 5.4.0
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core) = 4.2.37

%description
Shaded third-party dependency artifacts used by Apache Flink. This bootstrap
package currently builds the ASM, Guava, Netty, and core Jackson shaded
artifacts; the Swagger, JSON Schema, and JSONPath shaded modules
remain outside this reduced reactor. ZooKeeper uses the source-built 3.8.6
artifacts and Curator 5.4.0.

%prep
%autosetup -n flink-shaded-release-%{version}
%pom_xpath_set pom:project/pom:parent/pom:version 23
%pom_disable_module flink-shaded-netty-tcnative-dynamic
%pom_disable_module flink-shaded-netty-tcnative-static
%pom_disable_module flink-shaded-jackson-module-jsonSchema-2 flink-shaded-jackson-parent
%pom_disable_module flink-shaded-jsonpath flink-shaded-jackson-parent
%pom_disable_module flink-shaded-zookeeper-35 flink-shaded-zookeeper-parent
%pom_disable_module flink-shaded-zookeeper-36 flink-shaded-zookeeper-parent
%pom_disable_module flink-shaded-zookeeper-38 flink-shaded-zookeeper-parent
%pom_disable_module flink-shaded-swagger
%pom_remove_plugin -r :flatten-maven-plugin
%pom_remove_plugin -r :maven-antrun-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :maven-gpg-plugin
sed -i 's|<guava.version>33.5.0-jre</guava.version>|<guava.version>33.4.8-jre</guava.version>|' pom.xml
sed -i 's|<netty.version>4.2.6.Final</netty.version>|<netty.version>4.2.7.Final</netty.version>|' pom.xml
sed -i 's|<jackson.version>2.20.1</jackson.version>|<jackson.version>2.21.2</jackson.version>|' pom.xml
sed -i -e 's|<zookeeper.version>3.7.2</zookeeper.version>|<zookeeper.version>3.8.6</zookeeper.version>|' -e 's|<curator.version>5.9.0</curator.version>|<curator.version>5.4.0</curator.version>|' -e 's|<version>4.1.12.1</version>|<version>4.2.37</version>|' flink-shaded-zookeeper-parent/flink-shaded-zookeeper-37/pom.xml
python3 - <<'PYZKSHADE'
p = 'flink-shaded-zookeeper-parent/flink-shaded-zookeeper-37/pom.xml'
s = open(p).read()
start = s.find('        <dependency>\n            <groupId>io.netty</groupId>\n            <artifactId>netty-bom</artifactId>')
if start >= 0:
    end = s.find('        </dependency>', start)
    end = s.find('\n', end) + 1
    s = s[:start] + s[end:]
open(p, 'w').write(s)
PYZKSHADE
sed -i 's|2.20.1-21.0|2.21.2-21.0|g' flink-shaded-jackson-parent/pom.xml flink-shaded-jackson-parent/flink-shaded-jackson-2/pom.xml
python3 - <<'PYFDSHADE'
p = 'flink-shaded-jackson-parent/pom.xml'
s = open(p).read()
s = s.replace('<include>com.fasterxml.jackson.*:*</include>', '<include>com.fasterxml.jackson.*:*</include>\n                                    <include>ch.randelshofer:fastdoubleparser</include>')
s = s.replace('</relocations>', '    <relocation><pattern>ch.randelshofer.fastdoubleparser</pattern><shadedPattern>${shading.prefix}.jackson2.ch.randelshofer.fastdoubleparser</shadedPattern></relocation>\n                            </relocations>')
open(p, 'w').write(s)
PYFDSHADE
python3 - <<'PYEOF'
import xml.etree.ElementTree as ET
uri = 'http://maven.apache.org/POM/4.0.0'
ns = '{%s}' % uri
ET.register_namespace('', uri)
tree = ET.parse('pom.xml')
plugins = tree.getroot().find(ns + 'build/' + ns + 'pluginManagement/' + ns + 'plugins')
if plugins is None:
    raise SystemExit('root pluginManagement not found')
plugin = ET.SubElement(plugins, ns + 'plugin')
for tag, text in [
    ('groupId', 'org.apache.maven.plugins'),
    ('artifactId', 'maven-remote-resources-plugin'),
    ('version', '3.1.0'),
]:
    node = ET.SubElement(plugin, ns + tag)
    node.text = text
tree.write('pom.xml', encoding='UTF-8', xml_declaration=True)
PYEOF
sed -i 's|<version>3.6.0</version>|<version>3.6.2</version>|' pom.xml

%build
%mvn_build -j -f -- -Dmaven.test.skip=true

%install
%mvn_install

%check
jar tf flink-shaded-asm-9/target/flink-shaded-asm-9-9.9.1-%{version}.jar | grep -F 'org/apache/flink/shaded/asm9/org/objectweb/asm/ClassReader.class'
jar tf flink-shaded-guava-33/target/flink-shaded-guava-33.4.8-jre-%{version}.jar | grep -F 'org/apache/flink/shaded/guava33/com/google/common/collect/ImmutableList.class'
jar tf flink-shaded-netty-4/target/flink-shaded-netty-4.2.7.Final-%{version}.jar | grep -F 'org/apache/flink/shaded/netty4/io/netty/channel/Channel.class'
jar tf flink-shaded-jackson-parent/flink-shaded-jackson-2/target/flink-shaded-jackson-2.21.2-%{version}.jar | grep -F 'org/apache/flink/shaded/jackson2/com/fasterxml/jackson/databind/ObjectMapper.class'
jar tf flink-shaded-jackson-parent/flink-shaded-jackson-2/target/flink-shaded-jackson-2.21.2-%{version}.jar | grep -F 'org/apache/flink/shaded/jackson2/ch/randelshofer/fastdoubleparser/JavaDoubleParser.class'

jar tf flink-shaded-zookeeper-parent/flink-shaded-zookeeper-37/target/flink-shaded-zookeeper-3-3.8.6-%{version}.jar | grep -F 'org/apache/flink/shaded/zookeeper3/org/apache/zookeeper/ZooKeeper.class'
jar tf flink-shaded-zookeeper-parent/flink-shaded-zookeeper-37/target/flink-shaded-zookeeper-3-3.8.6-%{version}.jar | grep -F 'org/apache/flink/shaded/curator5/org/apache/curator/framework/CuratorFramework.class'
%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
