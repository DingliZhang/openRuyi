# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hbase_home   %{_libexecdir}/hbase
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           hbase
Version:        2.6.7
Release:        %autorelease
Summary:        Distributed column-family data store
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hbase.apache.org/
VCS:            git:https://github.com/apache/hbase.git
#!RemoteAsset:  sha256:c452b472439cc254925e42876b510d942af2fdcbf925c70eec9e1506d2c77374
Source0:        https://downloads.apache.org/hbase/%{version}/hbase-%{version}-src.tar.gz
Patch2000:      2000-update-agrona-version.patch
Patch2001:      2001-adapt-disruptor4-and-protobuf4.patch
Patch2002:      2002-skip-remote-resources.patch
Patch2003:      2003-remove-jsp-compiler-hooks.patch
Patch2004:      2004-remove-javax-activation-dependency.patch
Patch2005:      2005-use-jakarta-web-apis.patch
Patch2006:      2006-add-errorprone-annotations.patch
Patch2007:      2007-remove-unused-build-model-elements.patch
Patch2008:      2008-use-system-protobuf34.patch
Patch2009:      2009-use-system-protobuf2.patch
Patch2010:      2010-use-current-logging-stack.patch
Patch2011:      2011-use-current-small-library-versions.patch
Patch2012:      2012-pin-opentelemetry-dependencies.patch
Patch2013:      2013-fix-opentelemetry-alpha-version.patch
Patch2014:      2014-add-zookeeper-dependency.patch
Patch2015:      2015-use-metrics-jmx.patch
Patch2016:      2016-remove-test-dependencies.patch
Patch2017:      2017-trim-assembly-filesets.patch
Patch2018:      2018-trim-assembly-dependencies.patch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf34-compiler
BuildRequires:  protobuf2-compiler
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core) = 2.24.3
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j2-impl) = 2.24.3
BuildRequires:  mvn(org.slf4j:jul-to-slf4j) = 2.0.17
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer) = 1.5.3
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin) = 0.6.1
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.commons:commons-crypto) = 1.1.0
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations) = 4.9.3
BuildRequires:  mvn(org.apache.avro:avro:1.11.4)
BuildRequires:  mvn(org.agrona:agrona) = 1.22.0
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api) = 1.29.0
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-gson)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-miscellaneous)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-unsafe)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-netty)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-protobuf)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin) = 3.1.0
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine) = 3.3.1
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-jmx)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin) = 3.0.0
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 1.3.5
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jersey)
BuildRequires:  mvn(org.apache.hbase.thirdparty:hbase-shaded-jetty)

Requires:       java-25-openjdk-headless

%description
Apache HBase provides random, real-time read and write access to large
datasets. It supports a standalone mode as well as distributed operation
on the Hadoop Distributed File System.

%prep
%autosetup -n hbase-%{version} -N
mkdir -p hbase-assembly/target/maven-shared-archive-resources/META-INF
cp LICENSE.txt hbase-assembly/target/maven-shared-archive-resources/META-INF/LICENSE
cp NOTICE.txt hbase-assembly/target/maven-shared-archive-resources/META-INF/NOTICE
cp NOTICE.txt hbase-assembly/target/NOTICE.aggregate
%pom_remove_plugin org.apache.maven.plugins:maven-dependency-plugin hbase-server/pom.xml
%patch -P 2000 -p1
%patch -P 2001 -p1
%pom_disable_module hbase-shell
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r com.github.spotbugs:spotbugs-maven-plugin
%pom_remove_plugin -r org.apache.rat:apache-rat-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-checkstyle-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-javadoc-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-source-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-site-plugin
%pom_remove_plugin -r org.jacoco:jacoco-maven-plugin
%pom_remove_plugin -r org.codehaus.mojo:buildnumber-maven-plugin
%pom_remove_plugin -r com.diffplug.spotless:spotless-maven-plugin
%pom_remove_plugin -r org.codehaus.mojo:flatten-maven-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-enforcer-plugin
%pom_remove_plugin -r net.revelc.code:warbucks-maven-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-remote-resources-plugin
%pom_remove_plugin org.codehaus.mojo:exec-maven-plugin hbase-thrift/pom.xml
%pom_remove_plugin org.codehaus.mojo:exec-maven-plugin hbase-assembly/pom.xml
%pom_remove_dep org.apache.tomcat:tomcat-jasper hbase-server/pom.xml
%pom_remove_dep javax.servlet.jsp:javax.servlet.jsp-api hbase-server/pom.xml
%patch -P 2002 -p1
sed -i -e 's|<maven.antrun.version>1.8</maven.antrun.version>|<maven.antrun.version>3.1.0</maven.antrun.version>|' \
    -e 's|<license.bundles.dependencies>true</license.bundles.dependencies>|\0\n    <build.year>2026</build.year>|' pom.xml
grep -q '<build.year>' pom.xml || sed -i 's|</properties>|    <build.year>2026</build.year>\n  </properties>|' pom.xml
%pom_remove_dep org.apache.hbase:hbase-shell hbase-assembly/pom.xml
%pom_remove_dep org.hamcrest:hamcrest hbase-assembly/pom.xml
%pom_remove_dep org.junit.jupiter:junit-jupiter-api hbase-assembly/pom.xml
%pom_remove_dep org.junit.jupiter:junit-jupiter-engine hbase-assembly/pom.xml
%pom_remove_dep org.junit.jupiter:junit-jupiter-params hbase-assembly/pom.xml
%pom_remove_dep org.junit.platform:junit-platform-launcher hbase-assembly/pom.xml
%pom_remove_dep org.mockito:mockito-core hbase-assembly/pom.xml
%pom_remove_dep -r javax.activation:javax.activation-api
%pom_remove_dep -r org.xerial.snappy:snappy-java
%patch -P 2003 -p1
%patch -P 2004 -p1
%patch -P 2005 -p1
%patch -P 2006 -p1
%patch -P 2007 -p1
%patch -P 2008 -p1
%patch -P 2009 -p1
%patch -P 2010 -p1
%patch -P 2011 -p1
%patch -P 2012 -p1
%patch -P 2013 -p1

%patch -P 2014 -p1
%patch -P 2015 -p1
%patch -P 2016 -p1

%patch -P 2017 -p1
%patch -P 2018 -p1

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -G assembly:single -- -Dhadoop.profile=3.0 -DskipTests -Dmaven.test.skip=true -pl hbase-assembly -am

%install
%mvn_install

install -d target/openruyi-dist
tar -xf hbase-assembly/target/hbase-%{version}-bin.tar.gz --strip-components=1 -C target/openruyi-dist
distribution=target/openruyi-dist
install -d %{buildroot}%{hbase_home} %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{_bindir}
cp -a "$distribution/bin" "$distribution/lib" %{buildroot}%{hbase_home}/
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/hbase/
ln -rs %{buildroot}%{_sysconfdir}/hbase %{buildroot}%{hbase_home}/conf
find %{buildroot}%{hbase_home} %{buildroot}%{_sysconfdir}/hbase \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hbase_home}/lib

for command in hbase; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP=\${HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP:-true}
exec %{hbase_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
export HBASE_DISABLE_HADOOP_CLASSPATH_LOOKUP=true
"$PWD/target/openruyi-dist/bin/hbase" version > hbase-version.txt
grep -F "HBase %{version}" hbase-version.txt

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt
%config(noreplace) %{_sysconfdir}/hbase/
%{_bindir}/hbase
%{hbase_home}/

%changelog
%autochangelog
