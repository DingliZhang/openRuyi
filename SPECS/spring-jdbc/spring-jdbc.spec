# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           spring-jdbc
Version:        5.3.39
Release:        %autorelease
Summary:        Spring synchronous JDBC and transaction support
License:        Apache-2.0
URL:            https://spring.io/projects/spring-framework
VCS:            git:https://github.com/spring-projects/spring-framework.git
#!RemoteAsset:  sha256:c3c3c2fd8ad0e2a52ebd2ac54c90eaf71aa3fab54263756cd9f49287aada9157
Source0:        %{maven_central_mirror}/org/springframework/spring-core/%{version}/spring-core-%{version}-sources.jar
#!RemoteAsset:  sha256:3bae07f4adc8d183661e9b78fe4725ef737d547f834a65e5e7d87b961cf1aff2
Source1:        %{maven_central_mirror}/org/springframework/spring-beans/%{version}/spring-beans-%{version}-sources.jar
#!RemoteAsset:  sha256:2e0f504c99fbc81f9460e348f9d6a7a6d733bba61a20ddc5230d435ecc9cc94b
Source2:        %{maven_central_mirror}/org/springframework/spring-tx/%{version}/spring-tx-%{version}-sources.jar
#!RemoteAsset:  sha256:e4702fd6589fe9007a095e1a8585a24a12ef22a2019a0c2d7922ecb07d98c359
Source3:        %{maven_central_mirror}/org/springframework/spring-jdbc/%{version}/spring-jdbc-%{version}-sources.jar
Source4:        LICENSE
Patch1:         0001-spring-core-bootstrap.patch
Patch2:         0002-spring-beans-bootstrap.patch
Patch3:         0003-spring-tx-bootstrap.patch
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
Reduced Spring Framework core, beans, transaction, and JDBC artifacts for
the Hive metastore. This bootstrap build intentionally retains the synchronous
JDBC transaction API used by Hive and omits optional bytecode enhancement,
Kotlin reflection, Groovy, reactive, JCA, AOP, JNDI, embedded database, and
XML namespace integrations.

%prep
%autosetup -c -T -N
for spec in 'spring-core %{SOURCE0}' 'spring-beans %{SOURCE1}' 'spring-tx %{SOURCE2}' 'spring-jdbc %{SOURCE3}'; do
    set -- $spec
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE4} LICENSE

# Apply Java-reflection fallbacks before removing optional integrations.
patch -d spring-core -p1 < %{PATCH1}
patch -d spring-beans -p1 < %{PATCH2}
patch -d spring-tx -p1 < %{PATCH3}

# Bytecode enhancement and reactive/optional core integrations are outside
# the synchronous JDBC API required by Hive.
rm -rf spring-core/org/springframework/cglib \
    spring-core/org/springframework/objenesis \
    spring-core/org/springframework/core/codec \
    spring-core/org/springframework/core/io/buffer
rm -f spring-core/org/springframework/core/CoroutinesUtils.java \
    spring-core/org/springframework/core/KotlinReflectionParameterNameDiscoverer.java \
    spring-core/org/springframework/core/ReactiveAdapter.java \
    spring-core/org/springframework/core/ReactiveAdapterRegistry.java \
    spring-core/org/springframework/core/env/JOptCommandLinePropertySource.java \
    spring-core/org/springframework/core/type/filter/AspectJTypeFilter.java \
    spring-core/org/springframework/util/concurrent/MonoToListenableFutureAdapter.java

# Hive does not use Spring's Groovy bean DSL or CGLIB instantiation strategy.
rm -rf spring-beans/org/springframework/beans/factory/groovy
rm -f spring-beans/org/springframework/beans/factory/support/CglibSubclassingInstantiationStrategy.java

# Retain the synchronous transaction core. JCA, JTA, AOP/XML transaction
# configuration, events, and reactive transaction management are optional in
# upstream Spring and are not used by the Hive metastore transaction engine.
rm -rf spring-tx/org/springframework/jca \
    spring-tx/org/springframework/dao/annotation \
    spring-tx/org/springframework/transaction/config \
    spring-tx/org/springframework/transaction/event \
    spring-tx/org/springframework/transaction/interceptor \
    spring-tx/org/springframework/transaction/jta \
    spring-tx/org/springframework/transaction/reactive
rm -f spring-tx/org/springframework/dao/support/ChainedPersistenceExceptionTranslator.java \
    spring-tx/org/springframework/dao/support/PersistenceExceptionTranslationInterceptor.java \
    spring-tx/org/springframework/transaction/ReactiveTransactionManager.java
find spring-tx/org/springframework/transaction/annotation -type f -name '*.java' \
    ! -name Isolation.java ! -name Propagation.java ! -name Transactional.java -delete

# XML namespace, embedded-database, JNDI, and routing datasource helpers are
# optional integrations not used by the Hive metastore.
rm -rf spring-jdbc/org/springframework/jdbc/config \
    spring-jdbc/org/springframework/jdbc/datasource/embedded
rm -f spring-jdbc/org/springframework/jdbc/datasource/lookup/JndiDataSourceLookup.java \
    spring-jdbc/org/springframework/jdbc/datasource/lookup/AbstractRoutingDataSource.java \
    spring-jdbc/org/springframework/jdbc/datasource/lookup/IsolationLevelDataSourceRouter.java

%build
install -d target/{core,beans,tx,jdbc}-classes
COMMONS_LOGGING=$(xmvn-resolve commons-logging:commons-logging)
JSR305=$(xmvn-resolve com.google.code.findbugs:jsr305)
JAVAX_INJECT=$(xmvn-resolve javax.inject:javax.inject)
SNAKEYAML=$(xmvn-resolve org.yaml:snakeyaml)
BASE_CP="$COMMONS_LOGGING:$JSR305:$JAVAX_INJECT:$SNAKEYAML"

find spring-core/org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/core-sources
javac --release 11 -encoding UTF-8 -cp "$BASE_CP" -d target/core-classes @target/core-sources

find spring-beans/org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/beans-sources
javac --release 11 -encoding UTF-8 -cp "target/core-classes:$BASE_CP" -d target/beans-classes @target/beans-sources

find spring-tx/org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/tx-sources
javac --release 11 -encoding UTF-8 -cp "target/core-classes:target/beans-classes:$BASE_CP" -d target/tx-classes @target/tx-sources

find spring-jdbc/org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/jdbc-sources
javac --release 11 -encoding UTF-8 -cp "target/core-classes:target/beans-classes:target/tx-classes:$BASE_CP" -d target/jdbc-classes @target/jdbc-sources

# Runtime SQL error-code metadata is used by SQLException translators.
install -D spring-jdbc/org/springframework/jdbc/support/sql-error-codes.xml \
    target/jdbc-classes/org/springframework/jdbc/support/sql-error-codes.xml

for spec in core beans tx jdbc; do
    jar --create --file "target/spring-$spec.jar" -C "target/$spec-classes" .
done

cat > spring-core.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.springframework</groupId><artifactId>spring-core</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>commons-logging</groupId><artifactId>commons-logging</artifactId><version>1.3.5</version></dependency><dependency><groupId>com.google.code.findbugs</groupId><artifactId>jsr305</artifactId><version>3.0.2</version></dependency></dependencies></project>
POM
cat > spring-beans.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.springframework</groupId><artifactId>spring-beans</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.springframework</groupId><artifactId>spring-core</artifactId><version>%{version}</version></dependency><dependency><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1.0.5</version></dependency><dependency><groupId>org.yaml</groupId><artifactId>snakeyaml</artifactId><version>2.5</version></dependency></dependencies></project>
POM
cat > spring-tx.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.springframework</groupId><artifactId>spring-tx</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.springframework</groupId><artifactId>spring-core</artifactId><version>%{version}</version></dependency><dependency><groupId>org.springframework</groupId><artifactId>spring-beans</artifactId><version>%{version}</version></dependency></dependencies></project>
POM
cat > spring-jdbc.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.springframework</groupId><artifactId>spring-jdbc</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.springframework</groupId><artifactId>spring-core</artifactId><version>%{version}</version></dependency><dependency><groupId>org.springframework</groupId><artifactId>spring-beans</artifactId><version>%{version}</version></dependency><dependency><groupId>org.springframework</groupId><artifactId>spring-tx</artifactId><version>%{version}</version></dependency></dependencies></project>
POM
%mvn_artifact spring-core.pom target/spring-core.jar
%mvn_artifact spring-beans.pom target/spring-beans.jar
%mvn_artifact spring-tx.pom target/spring-tx.jar
%mvn_artifact spring-jdbc.pom target/spring-jdbc.jar

%install
%mvn_install

%check
jar tf target/spring-core.jar | grep -Fx 'org/springframework/core/ResolvableType.class'
jar tf target/spring-beans.jar | grep -Fx 'org/springframework/beans/BeanUtils.class'
jar tf target/spring-tx.jar | grep -Fx 'org/springframework/transaction/support/DefaultTransactionDefinition.class'
jar tf target/spring-jdbc.jar | grep -Fx 'org/springframework/jdbc/core/JdbcTemplate.class'
jar tf target/spring-jdbc.jar | grep -Fx 'org/springframework/jdbc/support/sql-error-codes.xml'
! jar tf target/spring-core.jar | grep -q 'org/springframework/cglib/'
cat > TestSpringJdbc.java <<'JAVA'
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.transaction.support.DefaultTransactionDefinition;
public class TestSpringJdbc {
  public static void main(String[] args) {
    JdbcTemplate template = new JdbcTemplate();
    DefaultTransactionDefinition definition = new DefaultTransactionDefinition();
    if (template == null || definition.getPropagationBehavior() != DefaultTransactionDefinition.PROPAGATION_REQUIRED) {
      throw new AssertionError("Spring JDBC smoke test failed");
    }
  }
}
JAVA
COMMONS_LOGGING=$(xmvn-resolve commons-logging:commons-logging)
javac -cp "target/spring-core.jar:target/spring-beans.jar:target/spring-tx.jar:target/spring-jdbc.jar" TestSpringJdbc.java
java -cp "target/spring-core.jar:target/spring-beans.jar:target/spring-tx.jar:target/spring-jdbc.jar:$COMMONS_LOGGING:." TestSpringJdbc

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
