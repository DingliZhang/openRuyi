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

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.esotericsoftware:kryo) = 5.6.2
BuildRequires:  mvn(commons-collections:commons-collections) = 3.2.2
BuildRequires:  mvn(org.apache.commons:commons-compress) = 1.26.0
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
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12.21)

Requires:       java-25-openjdk-headless

%description
Apache Flink runs stateful computations on unbounded and bounded data
streams. It provides APIs for streaming applications and SQL as well as
a distributed runtime.

%prep
%autosetup -n flink-%{version}

# FLINK-40459 enables Maven 3.9 upstream. Keep the Java and dependency checks.
%pom_xpath_set "pom:requireMavenVersion/pom:version[text()='[3.8.6]']" "[3.8.6,4)"
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r org.apache.rat:apache-rat-plugin
%pom_remove_plugin -r :maven-checkstyle-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :directory-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin
%pom_remove_plugin -r :maven-remote-resources-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-compiler-plugin flink-core || true
python3 - <<'PYEOF'
p = 'flink-core/src/main/java/org/apache/flink/api/common/io/FileInputFormat.java'
s = open(p).read()
s = s.replace('import org.apache.flink.api.common.io.compression.XZInputStreamFactory;\n', '')
s = s.replace('            XZInputStreamFactory.getInstance(),\n', '')
open(p, 'w').write(s)
import os
path = 'flink-core/src/main/java/org/apache/flink/api/common/io/compression/XZInputStreamFactory.java'
if os.path.exists(path):
    os.unlink(path)
PYEOF
python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
s = re.sub(r'(<artifactId>maven-remote-resources-plugin</artifactId>\s*<version>)3\.2\.0(</version>)', r'\g<1>3.1.0\g<2>', s)
s = re.sub(r'(<artifactId>commons-text</artifactId>\s*<version>)1\.10\.0(</version>)', r'\g<1>1.14.0\g<2>', s)
open(p, 'w').write(s)
PYEOF
%pom_disable_module flink-quickstart
%pom_disable_module flink-python
%pom_disable_module flink-walkthroughs
%pom_disable_module flink-docs
%pom_disable_module flink-gs-fs-hadoop flink-filesystems
%pom_disable_module flink-parquet flink-formats

# The package build skips Maven tests, so the reactor does not produce test JARs.
python3 - <<'PYEOF'
import re
p = 'pom.xml'
s = open(p).read()
for artifact in ['junit-bom', 'netty-bom', 'testcontainers-bom']:
    s = re.sub(r'(?ms)\s*<dependency>\s*<groupId>[^<]+</groupId>\s*<artifactId>' + artifact + r'</artifactId>.*?</dependency>', '\n', s)
open(p, 'w').write(s)
PYEOF

%pom_xpath_remove -r "//pom:dependency[
    pom:groupId='org.apache.flink' and pom:scope='test' and
    (pom:type='test-jar' or pom:classifier='tests')]"
%pom_xpath_remove '//pom:execution[pom:id="build-test-jars"]' flink-python
%pom_xpath_remove '//pom:plugin[pom:artifactId="maven-dependency-plugin"]/pom:executions/pom:execution[
    pom:configuration/pom:outputDirectory[normalize-space()="${project.build.directory}/test-dependencies"]]' flink-python

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -- -Dscala.version=2.12.21 -Dremoteresources.skip=true -pl flink-dist -am

%install
%mvn_install

distribution=flink-dist/target/flink-%{version}-bin/flink-%{version}
install -d %{buildroot}%{flink_home} %{buildroot}%{_sysconfdir}/flink %{buildroot}%{_bindir}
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
"$PWD/flink-dist/target/flink-%{version}-bin/flink-%{version}/bin/flink" --version > flink-version.txt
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
