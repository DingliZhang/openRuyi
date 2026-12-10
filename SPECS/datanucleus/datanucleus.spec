# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           datanucleus
Version:        6.0.10
Release:        %autorelease
Summary:        DataNucleus JDO persistence libraries
License:        Apache-2.0 AND CDDL-1.0
URL:            https://www.datanucleus.org/
#!RemoteAsset:  sha256:ee8d9c922f304845d4d7d91975cea8365e4f5d650e271cdf813a553b90f67725
Source0:        %{maven_central_mirror}/org/datanucleus/javax.jdo/3.2.0-release/javax.jdo-3.2.0-release-sources.jar
#!RemoteAsset:  sha256:9620b46f803c3eca42ee6765c4b5ed240e360dd7c6dd9d9adfbb3061ba27b28f
Source1:        %{maven_central_mirror}/org/datanucleus/datanucleus-core/%{version}/datanucleus-core-%{version}-sources.jar
#!RemoteAsset:  sha256:af0bf7672b40e5fd1d29f076d430f3132a761320eaf4e40cc2898949f1ea5717
Source2:        %{maven_central_mirror}/org/datanucleus/datanucleus-api-jdo/6.0.3/datanucleus-api-jdo-6.0.3-sources.jar
#!RemoteAsset:  sha256:d94eeb5b8ac5b916d8960584861615e05d077029aad532594d3d58508c4cd97f
Source3:        %{maven_central_mirror}/org/datanucleus/datanucleus-rdbms/%{version}/datanucleus-rdbms-%{version}-sources.jar
#!RemoteAsset:  sha256:a457c8a2b9cf924b44e0c299bcba349bc908ae8529d1dacd4af1061c4ceab29d
Source4:        %{maven_central_mirror}/javax/transaction/javax.transaction-api/1.3/javax.transaction-api-1.3-sources.jar
#!RemoteAsset:  sha256:78fc8207d394c91e329be90fc051e98180bd2a35c14e0df73f66a653c7aea19f
Source5:        %{maven_central_mirror}/javax/validation/validation-api/2.0.1.Final/validation-api-2.0.1.Final-sources.jar
#!RemoteAsset:  sha256:2387f48682d3475fd214a6b9c2d1ef732ae8ce9313a3b8f69e72449ce33c6068
Source6:        %{maven_central_mirror}/javax/cache/cache-api/1.1.1/cache-api-1.1.1-sources.jar
Source7:        LICENSE-apache
Source8:        LICENSE-cddl.txt
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)

%description
DataNucleus core, JDO API, and RDBMS store built from source. This bootstrap
build omits optional CDI injection, legacy Log4j 1, Ant task integration,
OSGi plugin registry support, external connection-pool plugins, and the
proprietary Oracle adapter. Derby and the built-in DBCP pool remain available.

%prep
%autosetup -c -T
for spec in 'javax.jdo %{SOURCE0}' 'datanucleus-core %{SOURCE1}' 'datanucleus-api-jdo %{SOURCE2}' 'datanucleus-rdbms %{SOURCE3}' 'javax.transaction %{SOURCE4}' 'validation %{SOURCE5}' 'cache %{SOURCE6}'; do
    set -- $spec
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE7} LICENSE-apache.txt
cp -p %{SOURCE8} LICENSE-cddl.txt
python3 - <<'PYDN'
from pathlib import Path
# JDK 25 no longer provides the CORBA PortableRemoteObject API. A direct JNDI
# object cast is sufficient for the non-CORBA persistence manager factory path.
p = Path('javax.jdo/javax/jdo/JDOHelper.java')
s = p.read_text()
s = s.replace('import javax.rmi.PortableRemoteObject;\n', '')
s = s.replace('return (PersistenceManagerFactory) PortableRemoteObject.narrow\n                (o, PersistenceManagerFactory.class);',
              'return (PersistenceManagerFactory) o;')
assert 'PortableRemoteObject' not in s
p.write_text(s)

# Optional integrations unavailable in the bootstrap dependency closure.
for name in [
    'datanucleus-core/org/datanucleus/CDIHandler.java',
    'datanucleus-core/org/datanucleus/plugin/OSGiBundleParser.java',
    'datanucleus-core/org/datanucleus/plugin/OSGiPluginRegistry.java',
    'datanucleus-core/org/datanucleus/util/Log4JLogger.java',
    'datanucleus-core/org/datanucleus/enhancer/EnhancerTask.java',
    'datanucleus-core/org/datanucleus/schema/SchemaToolTask.java',
    'datanucleus-core/org/datanucleus/store/schema/SchemaToolTask.java',
]:
    path = Path(name)
    if path.exists():
        path.unlink()

p = Path('datanucleus-core/org/datanucleus/util/NucleusLogger.java')
s = p.read_text()
s = s.replace('loggerClass = org.datanucleus.util.Log4JLogger.class;',
              'loggerClass = org.datanucleus.util.JRELogger.class;')
p.write_text(s)

p = Path('datanucleus-core/org/datanucleus/PersistenceNucleusContext.java')
s = p.read_text()
s = s.replace('    CDIHandler getCDIHandler();', '    Object getCDIHandler();')
p.write_text(s)

p = Path('datanucleus-core/org/datanucleus/PersistenceNucleusContextImpl.java')
s = p.read_text()
s = s.replace('import org.datanucleus.CDIHandler;\n', '')
s = s.replace('    private transient CDIHandler cdiHandler = null;\n', '')
s = s.replace('    /** Flag for whether we have initialised the CDIHandler. */\n    private transient boolean cdiHandlerInit = false;\n', '')
s = s.replace('        if (cdiHandler != null)\n        {\n            cdiHandler.close();\n        }\n', '')
start = s.index('    public CDIHandler getCDIHandler()')
end = s.index('\n    public boolean hasLevel2Cache()', start)
s = s[:start] + '    public Object getCDIHandler()\n    {\n        return null;\n    }\n' + s[end:]
p.write_text(s)

p = Path('datanucleus-api-jdo/org/datanucleus/api/jdo/JDOTypeConverterUtils.java')
s = p.read_text()
start = s.index('        if (nucCtx != null && nucCtx instanceof PersistenceNucleusContext)')
end = s.index('\n\n        // Create stateless AttributeConverter', start)
s = s[:start] + s[end+2:]
s = s.replace('import org.datanucleus.PersistenceNucleusContext;\n', '')
assert 'getCDIHandler' not in s
p.write_text(s)

# Only the built-in DBCP pool and no-pooling modes are retained.
p = Path('datanucleus-rdbms/org/datanucleus/store/rdbms/ConnectionFactoryImpl.java')
s = p.read_text()
for name in ['HikariCPConnectionPoolFactory', 'BoneCPConnectionPoolFactory', 'C3P0ConnectionPoolFactory', 'TomcatConnectionPoolFactory', 'DBCP2ConnectionPoolFactory']:
    s = s.replace(f'import org.datanucleus.store.rdbms.connectionpool.{name};\n', '')
for key, cls in [('HikariCP','HikariCPConnectionPoolFactory'), ('BoneCP','BoneCPConnectionPoolFactory'), ('C3P0','C3P0ConnectionPoolFactory'), ('Tomcat','TomcatConnectionPoolFactory'), ('DBCP2','DBCP2ConnectionPoolFactory')]:
    block = f'                else if (poolingType.equalsIgnoreCase("{key}"))\n                {{\n                    connPoolFactory = new {cls}();\n                }}\n'
    assert block in s, key
    s = s.replace(block, '')
p.write_text(s)
for name in ['BoneCPConnectionPoolFactory.java', 'C3P0ConnectionPoolFactory.java', 'DBCP2ConnectionPoolFactory.java', 'HikariCPConnectionPoolFactory.java', 'TomcatConnectionPoolFactory.java']:
    Path('datanucleus-rdbms/org/datanucleus/store/rdbms/connectionpool', name).unlink()

# The Oracle adapter requires the proprietary oracle.sql API. Derby does not use it.
for name in [
    'datanucleus-rdbms/org/datanucleus/store/rdbms/adapter/OracleAdapter.java',
    'datanucleus-rdbms/org/datanucleus/store/rdbms/mapping/OracleMappingManagerImpl.java',
    'datanucleus-rdbms/org/datanucleus/store/rdbms/mapping/column/OracleBlobColumnMapping.java',
    'datanucleus-rdbms/org/datanucleus/store/rdbms/mapping/column/OracleClobColumnMapping.java',
    'datanucleus-rdbms/org/datanucleus/store/rdbms/mapping/column/OracleXMLTypeColumnMapping.java',
    'datanucleus-rdbms/org/datanucleus/store/rdbms/mapping/java/OracleStringLobMapping.java',
]:
    Path(name).unlink()
p = Path('datanucleus-rdbms/org/datanucleus/store/rdbms/sql/expression/SQLExpressionFactory.java')
s = p.read_text()
s = s.replace('        expressionClassByMappingName.put(org.datanucleus.store.rdbms.mapping.java.OracleStringLobMapping.class.getName(), org.datanucleus.store.rdbms.sql.expression.StringExpression.class);\n', '')
s = s.replace('        literalClassByMappingName.put(org.datanucleus.store.rdbms.mapping.java.OracleStringLobMapping.class.getName(), org.datanucleus.store.rdbms.sql.expression.StringLiteral.class);\n', '')
assert 'OracleStringLobMapping' not in s
p.write_text(s)
p = Path('datanucleus-rdbms/plugin.xml')
s = p.read_text()
s = s.replace('        <datastore-adapter vendor-id="oracle" class-name="org.datanucleus.store.rdbms.adapter.OracleAdapter" priority="0"/>\n', '')
assert 'OracleAdapter' not in s
p.write_text(s)
PYDN

%build
python3 - <<'PYCP'
from pathlib import Path
matches = sorted(p for root in ('/usr/share/java', '/usr/lib/java') for p in Path(root).rglob('log4j-api*.jar'))
if not matches:
    raise SystemExit('missing log4j-api build jar')
Path('target').mkdir(exist_ok=True)
Path('target/log4j-api.path').write_text(str(matches[0]))
PYCP
LOG4J=$(cat target/log4j-api.path)
install -d target/{transaction,validation,cache,jdo,core,api,rdbms}-classes
# Transaction and cache annotation subpackages depend on the CDI API. DataNucleus
# uses only the non-annotation persistence/cache interfaces.
find javax.transaction -name '*.java' ! -name module-info.java ! -name Transactional.java ! -name TransactionScoped.java | LC_ALL=C sort > target/transaction-sources
javac --release 8 -encoding UTF-8 -d target/transaction-classes @target/transaction-sources
find validation -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/validation-sources
javac --release 8 -encoding UTF-8 -d target/validation-classes @target/validation-sources
find cache -name '*.java' ! -name module-info.java ! -path '*/annotation/*' | LC_ALL=C sort > target/cache-sources
javac --release 8 -encoding UTF-8 -d target/cache-classes @target/cache-sources
find javax.jdo -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/jdo-sources
javac --release 11 -encoding UTF-8 -cp target/transaction-classes -d target/jdo-classes @target/jdo-sources
find datanucleus-core -name '*.java' ! -name package-info.java | LC_ALL=C sort > target/core-sources
javac --release 11 -encoding UTF-8 -cp "target/transaction-classes:target/validation-classes:target/cache-classes:$LOG4J" -d target/core-classes @target/core-sources
find datanucleus-api-jdo -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/api-sources
javac --release 11 -encoding UTF-8 -cp "target/jdo-classes:target/core-classes:target/transaction-classes" -d target/api-classes @target/api-sources
find datanucleus-rdbms -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/rdbms-sources
javac --release 11 -encoding UTF-8 -cp "target/jdo-classes:target/core-classes:target/api-classes:target/transaction-classes" -d target/rdbms-classes @target/rdbms-sources
# Preserve service registrations, plugin metadata, schemas, and localized messages.
for spec in javax.jdo:jdo datanucleus-core:core datanucleus-api-jdo:api datanucleus-rdbms:rdbms javax.transaction:transaction validation:validation cache:cache; do
    src=${spec%%:*}
    dst=${spec##*:}
    (cd "$src" && find . -type f ! -name '*.java' -print0 | tar --null -cf - -T -) | (cd "target/$dst-classes" && tar -xf -)
    # DataNucleus only accepts plugin.xml from bundles whose symbolic name
    # starts with org.datanucleus when user bundles are disallowed.
    symbolic=$dst
    case $dst in
        core) symbolic='org.datanucleus' ;;
        api) symbolic='org.datanucleus.api.jdo' ;;
        rdbms) symbolic='org.datanucleus.store.rdbms' ;;
        jdo) symbolic='javax.jdo' ;;
    esac
    cat > "target/$dst.MANIFEST.MF" <<EOF_MANIFEST
Manifest-Version: 1.0
Bundle-SymbolicName: $symbolic;singleton:=true
Bundle-Version: 6.0

EOF_MANIFEST
    jar --create --file "target/$dst.jar" --manifest "target/$dst.MANIFEST.MF" -C "target/$dst-classes" .
done
cat > javax.transaction.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>javax.transaction</groupId><artifactId>javax.transaction-api</artifactId><version>1.3</version><packaging>jar</packaging></project>
POM
cat > validation.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>javax.validation</groupId><artifactId>validation-api</artifactId><version>2.0.1.Final</version><packaging>jar</packaging></project>
POM
cat > cache.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>javax.cache</groupId><artifactId>cache-api</artifactId><version>1.1.1</version><packaging>jar</packaging></project>
POM
cat > javax.jdo.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.datanucleus</groupId><artifactId>javax.jdo</artifactId><version>3.2.0-release</version><packaging>jar</packaging><dependencies><dependency><groupId>javax.transaction</groupId><artifactId>javax.transaction-api</artifactId><version>1.3</version></dependency></dependencies></project>
POM
cat > datanucleus-core.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.datanucleus</groupId><artifactId>datanucleus-core</artifactId><version>6.0.10</version><packaging>jar</packaging><dependencies><dependency><groupId>javax.transaction</groupId><artifactId>javax.transaction-api</artifactId><version>1.3</version></dependency><dependency><groupId>javax.validation</groupId><artifactId>validation-api</artifactId><version>2.0.1.Final</version></dependency><dependency><groupId>javax.cache</groupId><artifactId>cache-api</artifactId><version>1.1.1</version></dependency><dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-api</artifactId><version>2.24.3</version></dependency></dependencies></project>
POM
cat > datanucleus-api-jdo.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.datanucleus</groupId><artifactId>datanucleus-api-jdo</artifactId><version>6.0.3</version><packaging>jar</packaging><dependencies><dependency><groupId>org.datanucleus</groupId><artifactId>javax.jdo</artifactId><version>3.2.0-release</version></dependency><dependency><groupId>org.datanucleus</groupId><artifactId>datanucleus-core</artifactId><version>6.0.10</version></dependency></dependencies></project>
POM
cat > datanucleus-rdbms.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.datanucleus</groupId><artifactId>datanucleus-rdbms</artifactId><version>6.0.10</version><packaging>jar</packaging><dependencies><dependency><groupId>org.datanucleus</groupId><artifactId>datanucleus-core</artifactId><version>6.0.10</version></dependency></dependencies></project>
POM
%mvn_artifact javax.transaction.pom target/transaction.jar
%mvn_artifact validation.pom target/validation.jar
%mvn_artifact cache.pom target/cache.jar
%mvn_artifact javax.jdo.pom target/jdo.jar
%mvn_artifact datanucleus-core.pom target/core.jar
%mvn_artifact datanucleus-api-jdo.pom target/api.jar
%mvn_artifact datanucleus-rdbms.pom target/rdbms.jar

%install
%mvn_install

%check
jar tf target/jdo.jar | grep -Fx 'javax/jdo/PersistenceManagerFactory.class'
jar tf target/core.jar | grep -Fx 'org/datanucleus/NucleusContext.class'
jar tf target/core.jar | grep -Fx 'plugin.xml'
jar tf target/api.jar | grep -Fx 'org/datanucleus/api/jdo/JDOPersistenceManagerFactory.class'
jar tf target/rdbms.jar | grep -Fx 'org/datanucleus/store/rdbms/RDBMSStoreManager.class'
jar tf target/rdbms.jar | grep -Fx 'plugin.xml'
! jar tf target/rdbms.jar | grep -q 'OracleAdapter'

%files -f .mfiles
%license LICENSE-apache.txt LICENSE-cddl.txt

%changelog
%autochangelog
