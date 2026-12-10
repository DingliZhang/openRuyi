# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global flink_home   %{_libexecdir}/flink
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           flink
Version:        2.3.1
Release:        %autorelease
Summary:        Distributed stream and batch processing engine
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://flink.apache.org/
VCS:            git:https://github.com/apache/flink.git
#!RemoteAsset:  sha256:1b0218f25ac8b0c5789cd6955140e5557201980899f977ba14b695e27edba214
Source0:        https://downloads.apache.org/flink/flink-%{version}/flink-%{version}-src.tgz
Patch2000:      2000-print-cli-startup-errors.patch
Patch2001:      2001-align-build-dependency-versions.patch
Patch2002:      2002-add-csv-commons-io-dependency.patch
Patch2003:      2003-use-current-antrun-plugin.patch
Patch2004:      2004-use-log4j-slf4j2-binding.patch
Patch2005:      2005-trim-unavailable-examples.patch
Patch2006:      2006-trim-dist-reactor-artifacts.patch
Patch2007:      2007-adapt-runtime-optional-integrations.patch
Patch2008:      2008-remove-dist-exec-plugin.patch
Patch2009:      2009-fix-yarn-cli-null-cast.patch
Patch2010:      2010-remove-test-boms.patch
Patch2011:      2011-trim-dist-assemblies.patch
Patch2012:      2012-support-java-25-configuration.patch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  hadoop
BuildRequires:  mvn(com.esotericsoftware:kryo) = 5.6.2
BuildRequires:  mvn(commons-collections:commons-collections) = 3.2.2
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.roaringbitmap:RoaringBitmap) = 1.3.0
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine) = 2.6
BuildRequires:  mvn(com.ververica:forstjni:0.1.8)
BuildRequires:  mvn(com.ververica:frocksdbjni:8.10.0-ververica-1.0)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.apache.flink:flink-shaded-asm-9)
BuildRequires:  mvn(org.apache.flink:flink-shaded-guava)
BuildRequires:  mvn(org.apache.flink:flink-shaded-jackson)
BuildRequires:  mvn(org.apache.flink:flink-shaded-netty)
BuildRequires:  mvn(org.apache.pekko:pekko-slf4j_2.12) = 1.4.0
BuildRequires:  mvn(org.apache.pekko:pekko-remote_2.12) = 1.4.0
BuildRequires:  mvn(org.apache.flink:flink-shaded-zookeeper-3)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations) = 2.2.41
BuildRequires:  mvn(org.apache.hadoop:hadoop-common) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client) = 3.5.0
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core) = 3.5.0
BuildRequires:  mvn(at.yawk.lz4:lz4-java) = 1.10.4
BuildRequires:  mvn(io.airlift:aircompressor) = 0.27
BuildRequires:  mvn(com.ibm.icu:icu4j) = 77.1
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin) = 3.1.0
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl)
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12.21)

Requires:       java-25-openjdk-headless

%description
Apache Flink runs stateful computations on unbounded and bounded data
streams. It provides APIs for streaming applications and SQL as well as
a distributed runtime.

%prep
%autosetup -n flink-%{version} -N

# FLINK-40459 enables Maven 3.9 upstream. Keep the Java and dependency checks.
%pom_xpath_set "pom:requireMavenVersion/pom:version[text()='[3.8.6]']" "[3.8.6,4)"
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r com.github.eirslett:frontend-maven-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-jar-plugin flink-runtime-web/pom.xml
%pom_remove_plugin -r :git-commit-id-plugin
%pom_remove_plugin -r org.apache.rat:apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :maven-remote-resources-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-compiler-plugin flink-core || true
%patch -P 2000 -p1
%patch -P 2001 -p1
%patch -P 2002 -p1
%patch -P 2003 -p1
%patch -P 2004 -p1
%patch -P 2005 -p1
# patch removes the empty parent directory after deleting the only GPU example;
# the original source transformation left that empty directory in place.
install -d flink-examples/flink-examples-streaming/src/main/java/org/apache/flink/streaming/examples/gpu
%pom_disable_module flink-quickstart
%pom_disable_module flink-python
%pom_disable_module flink-walkthroughs
%pom_disable_module flink-docs
%pom_disable_module flink-gs-fs-hadoop flink-filesystems
%pom_disable_module flink-fs-hadoop-shaded flink-filesystems
%pom_disable_module flink-s3-fs-base flink-filesystems
%pom_disable_module flink-s3-fs-hadoop flink-filesystems
%pom_disable_module flink-s3-fs-presto flink-filesystems
%pom_disable_module flink-s3-fs-native flink-filesystems
%pom_disable_module flink-oss-fs-hadoop flink-filesystems
%pom_disable_module flink-azure-fs-hadoop flink-filesystems
sed -i 's|<flink.hadoop.version>2.10.2</flink.hadoop.version>|<flink.hadoop.version>3.5.0</flink.hadoop.version>|' pom.xml
sed -i 's|<zookeeper.version>3.7.2</zookeeper.version>|<zookeeper.version>3.8.6</zookeeper.version>|' pom.xml
sed -i 's|<lz4.version>1.10.3</lz4.version>|<lz4.version>1.10.4</lz4.version>|' pom.xml
sed -i 's|<version>67.1</version>|<version>77.1</version>|' flink-table/flink-table-common/pom.xml
sed -i 's|<artifactId>hadoop-hdfs</artifactId>|<artifactId>hadoop-hdfs-client</artifactId>|g' pom.xml flink-filesystems/flink-hadoop-fs/pom.xml flink-runtime/pom.xml
%pom_remove_dep org.codehaus.jackson:jackson-mapper-asl flink-filesystems/flink-hadoop-fs/pom.xml
%pom_remove_dep org.javassist:javassist flink-runtime/pom.xml
%pom_remove_dep com.github.oshi:oshi-core flink-runtime/pom.xml
%pom_remove_dep org.xerial.snappy:snappy-java flink-runtime/pom.xml
%pom_remove_dep tools.profiler:async-profiler flink-runtime/pom.xml
%pom_remove_dep org.apache.flink:flink-gs-fs-hadoop flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-oss-fs-hadoop flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-s3-fs-native flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-s3-fs-presto flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-s3-fs-hadoop flink-dist/pom.xml
%pom_remove_dep org.apache.flink:flink-azure-fs-hadoop flink-dist/pom.xml
%pom_remove_dep javax.activation:javax.activation-api flink-dist/pom.xml
%pom_remove_dep javax.xml.bind:jaxb-api flink-dist/pom.xml
%pom_xpath_remove "//pom:execution[pom:id='copy-javax-jars']" flink-dist/pom.xml
%pom_xpath_remove "//pom:execution[pom:id='bundle-java11-exclusive-dependencies']" flink-dist/pom.xml
%pom_remove_plugin org.apache.maven.plugins:maven-jar-plugin flink-dist/pom.xml
%pom_xpath_remove "//pom:execution[pom:id='plugins']" flink-dist/pom.xml
%patch -P 2006 -p1
%patch -P 2007 -p1
%patch -P 2008 -p1
%patch -P 2009 -p1
%pom_disable_module flink-parquet flink-formats

# The package build skips Maven tests, so the reactor does not produce test JARs.
%patch -P 2010 -p1

%pom_xpath_remove -r "//pom:dependency[
    pom:groupId='org.apache.flink' and pom:scope='test' and
    (pom:type='test-jar' or pom:classifier='tests')]"
%pom_xpath_remove '//pom:execution[pom:id="build-test-jars"]' flink-python
%pom_xpath_remove '//pom:plugin[pom:artifactId="maven-dependency-plugin"]/pom:executions/pom:execution[
    pom:configuration/pom:outputDirectory[normalize-space()="${project.build.directory}/test-dependencies"]]' flink-python

%patch -P 2011 -p1

%build
export JAVA_HOME=%{java_home}
%patch -P 2012 -p1
%mvn_build -j -f -- -Dscala.version=2.12.21 -Dremoteresources.skip=true -pl flink-dist -am

%install
%mvn_install

distribution=flink-dist/target/flink-%{version}-bin/flink-%{version}
install -d %{buildroot}%{flink_home} %{buildroot}%{_sysconfdir}/flink %{buildroot}%{_bindir}
mkdir -p "$distribution/log"
cp "$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)" "$distribution/lib/slf4j-api-2.0.17.jar"
cp "$(xmvn-resolve org.apache.logging.log4j:log4j-slf4j2-impl:2.24.3)" "$distribution/lib/log4j-slf4j2-impl-2.24.3.jar"
cp -a "$distribution/bin" "$distribution/lib" "$distribution/opt" "$distribution/plugins" %{buildroot}%{flink_home}/
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/flink/
ln -rs %{buildroot}%{_sysconfdir}/flink %{buildroot}%{flink_home}/conf
find %{buildroot}%{flink_home} %{buildroot}%{_sysconfdir}/flink \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{flink_home}/lib %{buildroot}%{flink_home}/opt

for command in flink sql-client.sh; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
exec %{flink_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
dist="$PWD/flink-dist/target/flink-%{version}-bin/flink-%{version}"
mkdir -p "$dist/log"
distjar=$(echo "$dist"/lib/flink-dist*.jar)
echo "diagnostic-distjar=$distjar"
if ! java -cp "$dist/bin/bash-java-utils.jar:$distjar" org.apache.flink.runtime.util.bash.BashJavaUtils UPDATE_AND_GET_FLINK_CONFIGURATION --configDir "$dist/conf" -flatten > bash-java-utils.txt 2>&1; then
    cat bash-java-utils.txt
    exit 1
fi
cat bash-java-utils.txt
cp "$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)" "$dist/lib/slf4j-api-2.0.17.jar"
cp "$(xmvn-resolve org.apache.logging.log4j:log4j-slf4j2-impl:2.24.3)" "$dist/lib/log4j-slf4j2-impl-2.24.3.jar"
export HADOOP_CLASSPATH="/usr/libexec/hadoop/share/hadoop/common/lib/*:/usr/libexec/hadoop/share/hadoop/common/*:/usr/libexec/hadoop/share/hadoop/hdfs/lib/*:/usr/libexec/hadoop/share/hadoop/hdfs/*:/usr/libexec/hadoop/share/hadoop/yarn/lib/*:/usr/libexec/hadoop/share/hadoop/yarn/*:/usr/libexec/hadoop/share/hadoop/mapreduce/lib/*:/usr/libexec/hadoop/share/hadoop/mapreduce/*"
set +e
"$dist/bin/flink" --version > flink-version.txt 2>&1
rc=$?
set -e
echo flink-version-rc=$rc
if [ "$rc" -ne 0 ]; then
    cat flink-version.txt
    for log in "$dist"/log/flink-*-client-*.log; do [ -f "$log" ] && { echo "=== $log"; cat "$log"; }; done
    exit 1
fi
cat flink-version.txt
grep -F "Version: %{version}" flink-version.txt

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE licenses/
%config(noreplace) %{_sysconfdir}/flink/
%{_bindir}/flink
%{_bindir}/sql-client.sh
%{flink_home}/

%changelog
%autochangelog
