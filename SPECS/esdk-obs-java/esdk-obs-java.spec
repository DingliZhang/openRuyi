# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           esdk-obs-java
Version:        3.26.9
Release:        %autorelease
Summary:        Java SDK for Huawei Cloud Object Storage Service
License:        Apache-2.0
URL:            https://github.com/huaweicloud/huaweicloud-sdk-java-obs
VCS:            git:https://github.com/huaweicloud/huaweicloud-sdk-java-obs.git
#!RemoteAsset:  sha256:e1e440b79e4643af2b4b8804dac37c86bc6623a43f2d7e4f62ec19301392bfcc
Source0:        https://codeload.github.com/huaweicloud/huaweicloud-sdk-java-obs/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.jamesmurty.utils:java-xmlbuilder)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)

%description
The OBS SDK provides object and bucket operations, authentication and
multipart transfers for the Hadoop Huawei Cloud filesystem.

%prep
%autosetup -n huaweicloud-sdk-java-obs-%{version}
# Use the Maven artifact instead of repackaging the dependencies as a second archive.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-shade-plugin
%pom_remove_plugin :maven-javadoc-plugin
# Use the Java implementations already packaged for Hadoop.
%pom_change_dep com.squareup.okhttp3:okhttp-jvm :okhttp:any
%pom_change_dep com.squareup.okio:okio-jvm :okio:any
# OkHttp 3 takes the media type before the request body.
sed -i 's/RequestBody.create("", null)/RequestBody.create(null, "")/' \
    app/src/main/java/com/obs/services/internal/RestConnectionService.java
sed -i 's/RequestBody.create(content.getBytes(StandardCharsets.UTF_8), MediaType.parse(mimeType))/RequestBody.create(MediaType.parse(mimeType), content.getBytes(StandardCharsets.UTF_8))/' \
    app/src/main/java/com/obs/services/internal/service/AbstractRequestConvertor.java

%files -f .mfiles
%doc README.MD README-Java.md
%license LICENSE Notice.MD

%changelog
%autochangelog
