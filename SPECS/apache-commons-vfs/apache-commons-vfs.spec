# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-vfs
Version:        2.10.0
Release:        %autorelease
Summary:        Virtual file system for Java
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-vfs/
VCS:            git:https://github.com/apache/commons-vfs.git
#!RemoteAsset:  sha256:42613722d3d002eaa806a67d8783ae7980dd9c87b34958d329c2d0532451ee10
Source0:        https://codeload.github.com/apache/commons-vfs/tar.gz/refs/tags/rel/commons-vfs-%{version}#/commons-vfs-rel-commons-vfs-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pmodule-name,!jacoco
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DbuildNumber.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.jcraft:jsch)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(commons-net:commons-net)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs)
BuildRequires:  mvn(org.apache.hadoop:hadoop-hdfs-client)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Apache Commons VFS provides a uniform API for files on local, remote and
in-memory file systems. It supports archives, HTTP and HTTPS, FTP and FTPS,
and SFTP through JSch.

%package        ant
Summary:        Apache Commons VFS tasks for Ant

%description    ant
Ant tasks and types for working with files through Apache Commons VFS.

%package        hdfs
Summary:        Hadoop distributed file system provider for Apache Commons VFS

%description    hdfs
The HDFS provider exposes Hadoop files and directories through the
Apache Commons VFS API.

%prep
%autosetup -n commons-vfs-rel-commons-vfs-%{version}
# The Jackrabbit adapters are separate, optional artifacts.
%pom_disable_module commons-vfs2-jackrabbit1
%pom_disable_module commons-vfs2-jackrabbit2
%pom_disable_module commons-vfs2-examples
%pom_disable_module commons-vfs2-distribution

# The imported JUnit and Log4j BOMs only manage the test dependencies.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" commons-vfs2 commons-vfs2-ant commons-vfs2-hdfs
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import']"

# Omit the obsolete HttpClient 3 providers. Keep the URL parser using the
# VFS URI encoder shared with GenericURLFileName.
%pom_remove_dep commons-httpclient:commons-httpclient commons-vfs2
providers=commons-vfs2/src/main/java/org/apache/commons/vfs2/provider
registry=commons-vfs2/src/main/resources/org/apache/commons/vfs2/impl/providers.xml
rm -r "$providers"/{http,https}
%pom_xpath_remove "/providers/provider[scheme/@name='http3' or scheme/@name='http3s']" "$registry"
sed -i '/<!-- The default http3/d' "$registry"
sed -i -e '/import org.apache.commons.httpclient.URIException;/d' \
    -e 's/org.apache.commons.httpclient.util.URIUtil/org.apache.commons.vfs2.util.URIUtils/' \
    -e 's/URIUtil\.encodePath/URIUtils.encodePath/g' \
    -e '/@throws URIException/d' \
    -e 's/URIException, //;s/, URIException//' "$providers/URLFileName.java"

# Use the URI parser from the HTTP 5 provider for HDFS.
sed -i -e 's/provider\.http\.HttpFileNameParser/provider.http5.Http5FileNameParser/' \
    -e 's/HttpFileNameParser.getInstance()/Http5FileNameParser.getInstance()/' \
    commons-vfs2-hdfs/src/main/java/org/apache/commons/vfs2/provider/hdfs/HdfsFileProvider.java

%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin . commons-vfs2-ant commons-vfs2-hdfs
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-antrun-plugin commons-vfs2
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" commons-vfs2 commons-vfs2-ant commons-vfs2-hdfs
%pom_xpath_set "pom:execution[pom:id='javadoc.resources']/pom:phase" none
%pom_remove_plugin :apache-rat-plugin

# Keep the automatic module name and skip release and reporting artifacts.
%pom_add_plugin :maven-source-plugin . '
  <executions><execution><id>create-source-jar</id><phase>none</phase></execution></executions>'
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'

%mvn_package :commons-vfs2-ant ant
%mvn_package :commons-vfs2-hdfs hdfs

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%files ant -f .mfiles-ant
%license LICENSE.txt NOTICE.txt

%files hdfs -f .mfiles-hdfs
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
