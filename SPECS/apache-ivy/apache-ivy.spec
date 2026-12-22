# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-ivy
Version:        2.6.0
Release:        %autorelease
Summary:        Apache Ivy dependency manager and Ant tasks
License:        Apache-2.0
URL:            https://ant.apache.org/ivy/
VCS:            git:https://github.com/apache/ant-ivy.git
#!RemoteAsset:  sha256:7f1672308700c9325649edfdc36879b733852f296b2b1c09e647bd5edfe2ebbd
Source0:        https://codeload.github.com/apache/ant-ivy/tar.gz/refs/tags/rel/%{version}#/ant-ivy-rel-%{version}.tar.gz
#!RemoteAsset:  sha256:52d6c471dabe9a53d0e448e6cc1a7327bb4faf1909278302d76c8f367bd89d93
Source1:        https://maven.aliyun.com/repository/central/org/apache/ivy/ivy/%{version}/ivy-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -f

# Use the SSH agent support built into the system JSch library.
Patch0:         2000-use-jsch-agent-connector.patch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-vfs2)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.bouncycastle:bcpg-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(oro:oro)

%description
Apache Ivy resolves, retrieves and publishes dependencies. It provides
Ant tasks, a command-line interface and a Java API used by Spark and Hive.

%prep
%autosetup -n ant-ivy-rel-%{version} -p1
cp -p %{SOURCE1} pom.xml
%pom_remove_parent
%pom_xpath_remove "pom:dependency[starts-with(pom:artifactId,'jsch.agentproxy')]"
%pom_change_dep :bcpg-jdk15on org.bouncycastle:bcpg-jdk18on:any
%pom_change_dep :bcprov-jdk15on org.bouncycastle:bcprov-jdk18on:any

# JDK 14 removed Pack200. Keep Ivy's update-site decoder by using
# the corresponding implementation from Commons Compress.
%pom_add_dep org.apache.commons:commons-compress
sed -i 's/java\.util\.jar\.Pack200/org.apache.commons.compress.java.util.jar.Pack200/' \
    src/java/org/apache/ivy/util/FileUtil.java
sed -i '/<target name="compile-core"/,/<\/javac>/s|<javac srcdir|<javac classpathref="lib.classpath" srcdir|' build.xml
sed -i '/^Import-Package:/a\ org.apache.commons.compress.java.util.jar,' META-INF/MANIFEST.MF

%build
mkdir -p lib
for dep in org.apache.ant:ant org.apache.commons:commons-compress org.apache.commons:commons-vfs2 \
           org.apache.httpcomponents:{httpclient,httpcore} \
           com.jcraft:jsch oro:oro org.bouncycastle:{bcpg,bcprov}-jdk18on; do
    ln -s "$(xmvn-resolve "$dep")" lib/
done
%ant -Dbuild.version=%{version} -Dbundle.version=%{version} \
    -Dpubdate="$(date -u -d "@$SOURCE_DATE_EPOCH" +%%Y%%m%%d%%H%%M%%S)" /offline jar
%mvn_artifact -DrequiresJava=8 pom.xml build/artifact/jars/ivy.jar

%files -f .mfiles
%doc README.adoc
%license LICENSE NOTICE

%changelog
%autochangelog
