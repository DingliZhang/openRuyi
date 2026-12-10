# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           derby
Version:        10.17.1.0
Release:        %autorelease
Summary:        Apache Derby embedded Java database
License:        Apache-2.0
URL:            https://db.apache.org/derby/
VCS:            git:https://github.com/apache/derby.git
#!RemoteAsset:  sha256:7f8581d16b8815f6e2799620e7f109abd5a44e4979558a033ee3ba1280ec8739
Source0:        https://archive.apache.org/dist/db/derby/db-derby-%{version}/db-derby-%{version}-src.tar.gz
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  javacc

%description
Apache Derby embedded database engine, built from source for the Hive
metastore bootstrap.

%prep
%autosetup -n db-derby-%{version}-src
cp -p %{SOURCE1} LICENSE.txt

%build
install -d target/generated target/extra/org/apache/derby/shared/common/sanity target/classes target/clientloc target/locales
java -cp %{_javadir}/javacc/javacc.jar javacc \
    -OUTPUT_DIRECTORY="$PWD/target/generated" \
    java/org.apache.derby.engine/org/apache/derby/impl/sql/compile/sqlgrammar.jj
rm -f target/generated/CharStream.java target/generated/ParseException.java target/generated/Token.java
python3 - <<'PYDERBY'
from pathlib import Path
state = Path('java/org.apache.derby.commons/org/apache/derby/shared/common/sanity/SanityState.tmpl').read_text().replace('@SANE@', 'false')
Path('target/extra/org/apache/derby/shared/common/sanity/SanityState.java').write_text(state)
p = Path('java/org.apache.derby.engine/org/apache/derby/impl/sql/compile/Token.java')
s = p.read_text()
insert = '''
  public static Token newToken(int ofKind, String image)
  {
    Token t = newToken(ofKind);
    t.kind = ofKind;
    t.image = image;
    return t;
  }
'''
if 'newToken(int ofKind, String image)' not in s:
    pos = s.rfind('}')
    s = s[:pos] + insert + s[pos:]
    p.write_text(s)
PYDERBY
{
    find java/org.apache.derby.commons java/org.apache.derby.engine -name '*.java' ! -name module-info.java ! -name EmbeddedActivator.java
    find target/extra target/generated -name '*.java'
} | LC_ALL=C sort > target/sources
javac -encoding UTF-8 -d target/classes @target/sources
javac -encoding UTF-8 -cp target/classes -d target/build-classes \
    java/build/org/apache/derbyBuild/splitmessages.java \
    java/build/org/apache/derbyBuild/ClassSizeCrawler.java
# Generate the cache size catalog required when the engine boots.
install -d target/generated-catalog
java -cp target/build-classes:target/classes \
    -DWS="$PWD" \
    -DclassDir="$PWD/target/classes" \
    -Dout="$PWD/target/generated-catalog/ClassSizeCatalogImpl.java" \
    -Dprefix.1=org.apache.derby.iapi.types \
    -Dprefix.2=org.apache.derby.impl \
    org.apache.derbyBuild.ClassSizeCrawler \
    org.apache.derby.iapi.types.DataValueDescriptor \
    org.apache.derby.impl.store.raw.data.RecordId \
    org.apache.derby.iapi.store.raw.ContainerKey \
    org.apache.derby.iapi.services.cache.SizedCacheable \
    java.lang.ref.WeakReference java.math.BigDecimal java.util.ArrayList \
    java.util.GregorianCalendar java.util.Vector
javac -encoding UTF-8 -cp target/classes -d target/classes target/generated-catalog/ClassSizeCatalogImpl.java
# Generate English messages from the XML descriptor, then split them into the
# per-hash resource bundles used by Derby's message service.
python3 - <<'PYDERBYMESSAGES'
import xml.etree.ElementTree as ET
root = ET.parse('java/org.apache.derby.engine/org/apache/derby/loc/messages.xml').getroot()
with open('target/messages_en.properties', 'w', encoding='utf-8') as out:
    for msg in root.findall('.//msg'):
        name = (msg.findtext('name') or '').strip()
        text = (msg.findtext('text') or '').replace('\n', '\\n').replace("'", "''")
        out.write(name + '=' + text + '\n')
PYDERBYMESSAGES
mkdir -p target/classes/org/apache/derby/loc target/locales/org/apache/derby/loc
java -cp target/classes:target/build-classes org.apache.derbyBuild.splitmessages \
    target/classes/org/apache/derby/loc target/clientloc target/locales/org/apache/derby/loc \
    target/messages_en.properties
# Register the embedded JDBC driver for Java's service loader.
install -d target/classes/META-INF/services
echo org.apache.derby.iapi.jdbc.AutoloadedDriver > target/classes/META-INF/services/java.sql.Driver
# Copy engine resources needed by the embedded database.
cp -p java/org.apache.derby.engine/org/apache/derby/modules.properties target/classes/org/apache/derby/modules.properties
cp -p java/org.apache.derby.engine/org/apache/derby/impl/jdbc/metadata.properties target/classes/org/apache/derby/impl/jdbc/metadata.properties
cp -p java/org.apache.derby.engine/org/apache/derby/impl/sql/catalog/metadata_net.properties target/classes/org/apache/derby/impl/sql/catalog/metadata_net.properties
install -d target/classes/org/apache/derby/info/engine
cat > target/classes/org/apache/derby/info/engine/info.properties <<'EOFINFO'
derby.version=%{version}
derby.build.clean=true
EOFINFO
jar --create --file target/derby.jar -C target/classes .
cat > derby.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.derby</groupId><artifactId>derby</artifactId><version>10.17.1.0</version><packaging>jar</packaging></project>
POM
%mvn_artifact derby.pom target/derby.jar

%install
%mvn_install

%check
jar tf target/derby.jar | grep -Fx 'org/apache/derby/iapi/jdbc/AutoloadedDriver.class'
jar tf target/derby.jar | grep -Eq '^org/apache/derby/loc/m[0-9]+_en\.properties$'
cat > target/Smoke.java <<'EOFJAVA'
import java.sql.*;
public class Smoke {
  public static void main(String[] args) throws Exception {
    try (Connection c = DriverManager.getConnection("jdbc:derby:memory:smoke;create=true");
         Statement s = c.createStatement()) {
      s.execute("create table smoke_test(id integer)");
      s.execute("insert into smoke_test values (1)");
      try (ResultSet r = s.executeQuery("select count(*) from smoke_test")) {
        r.next();
        if (r.getInt(1) != 1) throw new IllegalStateException();
      }
    }
  }
}
EOFJAVA
javac -cp target/derby.jar -d target/check-classes target/Smoke.java
java -cp target/derby.jar:target/check-classes Smoke

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
