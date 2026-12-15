# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jimfs
Version:        1.3.2
Release:        %autorelease
Summary:        In-memory file system for the Java NIO file API
License:        Apache-2.0
URL:            https://github.com/google/jimfs
VCS:            git:https://github.com/google/jimfs.git
#!RemoteAsset:  sha256:c693a8bf427c10047507aba880b96d3ed4fa609fd0a55a8b61011f9980f01b47
Source0:        https://codeload.github.com/google/jimfs/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -P'!errorprone-enabled'

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Jimfs implements the Java NIO file system API in memory. It supports
configurable Unix and Windows path semantics, file attributes and watchers.

%prep
%autosetup
%pom_remove_plugin :central-publishing-maven-plugin
%pom_add_dep com.google.errorprone:error_prone_annotations::provided jimfs
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin . jimfs

# Register the single NIO provider directly using ServiceLoader's descriptor.
%pom_xpath_remove '//pom:annotationProcessorPaths'
%pom_remove_dep com.google.auto.service:auto-service-annotations . jimfs
sed -i '/^import com.google.auto.service.AutoService;/d; /^@AutoService(FileSystemProvider.class)/d' \
    jimfs/src/main/java/com/google/common/jimfs/SystemJimfsFileSystemProvider.java
mkdir -p jimfs/src/main/resources/META-INF/services
echo com.google.common.jimfs.SystemJimfsFileSystemProvider > \
    jimfs/src/main/resources/META-INF/services/java.nio.file.spi.FileSystemProvider

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
