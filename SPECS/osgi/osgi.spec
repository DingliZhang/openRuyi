# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi
Version:        8.0.0
Release:        %autorelease
Summary:        OSGi framework and compendium API bundles
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
# Each API has its own release cadence. Use the tag for the published bundle.
#!RemoteAsset:  sha256:7b991dab1c5f4d2ffcae12800e23a0b7efc3238f91989dd06fc4a726c2a52e38
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r6-cmpn-spec-final#/osgi-r6-cmpn-spec-final.tar.gz
#!RemoteAsset:  sha256:60e1e489b99542c68bfde01f4846d3d8d02b139ecf297e0de7a49afb38e3eeaf
Source1:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r7-cmpn-spec-final#/osgi-r7-cmpn-spec-final.tar.gz
#!RemoteAsset:  sha256:852a0c4baec0f76725188ee0ad27858f1dc3738f9c02fabfcaa4ca054a359c67
Source2:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r8-core-final#/osgi-r8-core-final.tar.gz
#!RemoteAsset:  sha256:df4a3ca1d4062e6de9c240e7c40fc2924aec465715dbecdc2234efdee294d566
Source3:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r8-cmpn-final#/osgi-r8-cmpn-final.tar.gz
Source4:        pom.xml
#!RemoteAsset:  sha256:65db7b4d26c5d736b50bce0a8919b5f16cf0322c6d1dfdb3cf83d68160e3800d
Source5:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r6-core-spec-final#/osgi-r6-core-spec-final.tar.gz
#!RemoteAsset:  sha256:935bbe30bd3e39da6802118e2b526347e0610b64bcc8d758cc6e2d37cc621de9
Source6:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/8.1.0.cmpn#/osgi-8.1.0.cmpn.tar.gz

# Published module POMs and OSGi bundle manifests.
#!RemoteAsset:  sha256:5c31df9392c0479b5f812f7f8480cfb2f72b6d49aef2854b7d916e06b0b10cac
Source10:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.dto/1.0.0/org.osgi.dto-1.0.0.pom
Source50:       osgi-dto.mf
#!RemoteAsset:  sha256:67db592706bec6cedf4bddf66ba649ad51240cdf129e34905e6efc8f90210933
Source11:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.framework/1.8.0/org.osgi.framework-1.8.0.pom
Source51:       osgi-framework.mf
#!RemoteAsset:  sha256:8285de84ee4e200b43cab180a54d723adb62b63c5d6a063dcc7e3190296ba231
Source12:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.namespace.contract/1.0.0/org.osgi.namespace.contract-1.0.0.pom
Source52:       osgi-namespace-contract.mf
#!RemoteAsset:  sha256:5ef72894a9a31ad4226c61dc4a105f9b75672d3d41ce3aca5e89a7d691e00283
Source13:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.namespace.extender/1.0.1/org.osgi.namespace.extender-1.0.1.pom
Source53:       osgi-namespace-extender.mf
#!RemoteAsset:  sha256:643a997a8fde9dd69ae56862363f78cce2798a41062acb05ef90734ec0b6f901
Source14:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.namespace.implementation/1.0.0/org.osgi.namespace.implementation-1.0.0.pom
Source54:       osgi-namespace-implementation.mf
#!RemoteAsset:  sha256:fefc9db2ffc806f34807afa54c32d3455bbe0f4c59b4d3718697c41bde25e41b
Source15:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.namespace.service/1.0.0/org.osgi.namespace.service-1.0.0.pom
Source55:       osgi-namespace-service.mf
#!RemoteAsset:  sha256:83acdf225ffb9a4a7bc582f53a4145a1f2c3bdbb428e033c00966f63c610e820
Source16:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.resource/1.0.0/org.osgi.resource-1.0.0.pom
Source56:       osgi-resource.mf
#!RemoteAsset:  sha256:138f758db02fb96705c1e28f229f936ad41c88284b95e2d03e1126a6f0508c4a
Source17:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.cm/1.5.0/org.osgi.service.cm-1.5.0.pom
Source57:       osgi-service-cm.mf
#!RemoteAsset:  sha256:0d1d8a90a07e081b0121ec1e828a55bb9d4d44aed22bda9429912a2101468b6a
Source18:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.coordinator/1.0.2/org.osgi.service.coordinator-1.0.2.pom
Source58:       osgi-service-coordinator.mf
#!RemoteAsset:  sha256:21c2950c1092fdb38ec084586b8ef5a54e5d1d0495f54a8247e02ebaed44328b
Source19:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.log/1.3.0/org.osgi.service.log-1.3.0.pom
Source59:       osgi-service-log.mf
#!RemoteAsset:  sha256:47397153d52ba29f4df8e2b83c615d2fcecacae50598832d473532e86105c1ac
Source20:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.metatype/1.4.0/org.osgi.service.metatype-1.4.0.pom
Source60:       osgi-service-metatype.mf
#!RemoteAsset:  sha256:f8ae51b0c24450a5cf1cbfd21343951ab4063df9cb373942437d23e94e130042
Source21:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.metatype.annotations/1.4.0/org.osgi.service.metatype.annotations-1.4.0.pom
Source61:       osgi-service-metatype-annotations.mf
#!RemoteAsset:  sha256:4066fca715aac32fe3ce0bc7bf81297bfd7130ebb6090cc9652adf7b2a807f19
Source22:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.repository/1.1.0/org.osgi.service.repository-1.1.0.pom
Source62:       osgi-service-repository.mf
#!RemoteAsset:  sha256:b8f3149652e899d9d163fcf204a483d42abbf4ea13ffecc8d9a3322c817ce1c2
Source23:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.resolver/1.1.1/org.osgi.service.resolver-1.1.1.pom
Source63:       osgi-service-resolver.mf
#!RemoteAsset:  sha256:755751ab6c37a1a31afb5b9e4a595c0dd2efd2b50d703b21255b827c50ed6153
Source24:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.serviceloader/1.0.0/org.osgi.service.serviceloader-1.0.0.pom
Source64:       osgi-service-serviceloader.mf
#!RemoteAsset:  sha256:f4edd84181157d436818d46565d480379c1b07001d5cb130b406719729115ea8
Source25:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.util.function/1.2.0/org.osgi.util.function-1.2.0.pom
Source65:       osgi-util-function.mf
#!RemoteAsset:  sha256:9ba6956fe9fa16b81ef10e8ef14103e16c04b8a0024150b6d0329f917ef2e216
Source26:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.util.promise/1.2.0/org.osgi.util.promise-1.2.0.pom
Source66:       osgi-util-promise.mf
#!RemoteAsset:  sha256:2f7a121abcac753e5cb0f82e3fee0da47959579869e304d8c2fb6e8763e43129
Source27:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.util.tracker/1.5.4/org.osgi.util.tracker-1.5.4.pom
Source67:       osgi-util-tracker.mf
#!RemoteAsset:  sha256:229a7e0c6023e693e50b93bcd30e49d1cd10e519d9615e18696dd0ecfa1b9dd7
Source28:       https://maven.aliyun.com/repository/central/org/osgi/osgi.annotation/8.1.0/osgi.annotation-8.1.0.pom
#!RemoteAsset:  sha256:42a22743fb32df6543536f78add4fcfd2557c8af5d0bf0aff5ba9d7491cde350
Source29:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.core/6.0.0/org.osgi.core-6.0.0.pom
#!RemoteAsset:  sha256:b08d9623c0cce5ca366026da96575b305fcf526b5893b17520ef413c4da24c42
Source30:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.jdbc/1.1.0/org.osgi.service.jdbc-1.1.0.pom
Source70:       osgi-service-jdbc.mf
#!RemoteAsset:  sha256:adb1ade8530cd1802d5dc2cb5cbdbc3acea0b42274c4254fb5ff5ec85a272715
Source31:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.component.annotations/1.5.0/org.osgi.service.component.annotations-1.5.0.pom
Source71:       osgi-service-component-annotations.mf
#!RemoteAsset:  sha256:51495ce540f383ef63f191183999ddf43f81f7357b111b7f2cb706a7bbe1caf8
Source32:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.event/1.4.1/org.osgi.service.event-1.4.1.pom
Source72:       osgi-service-event.mf
#!RemoteAsset:  sha256:6ea483cea177e91310984c6452e694aa20801951b501f17cb9ba114328c2cc26
Source33:       https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.prefs/1.1.2/org.osgi.service.prefs-1.1.2.pom
Source73:       osgi-service-prefs.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
Interfaces for the OSGi framework, resource model, service APIs and
utility libraries. Each bundle retains its upstream version and manifest.

%package annotation
Version:        8.1.0
Summary:        OSGi bundle and versioning annotations

%description annotation
The OSGi annotations record bundle requirements, capabilities, and package
versioning information in Java source files.

%package core
Version:        6.0.0
Summary:        OSGi Core Release 6 APIs

%description core
The OSGi Core APIs include framework interfaces, resource and wiring APIs,
and utilities for tracking bundles and services.

%package service-jdbc
Version:        1.1.0
Summary:        OSGi JDBC service API

%description service-jdbc
The OSGi JDBC service API defines the DataSourceFactory interface used
by database drivers to register and create JDBC data sources.

%package dto
Version:        1.0.0
Summary:        OSGi Data transfer objects

%description dto
The org.osgi.dto module provides the OSGi data transfer objects.

%package framework
Version:        1.8.0
Summary:        OSGi Framework and wiring APIs

%description framework
The org.osgi.framework module provides the OSGi framework and wiring apis.

%package namespace-contract
Version:        1.0.0
Summary:        OSGi Contract namespace

%description namespace-contract
The org.osgi.namespace.contract module provides the OSGi contract namespace.

%package namespace-extender
Version:        1.0.1
Summary:        OSGi Extender namespace

%description namespace-extender
The org.osgi.namespace.extender module provides the OSGi extender namespace.

%package namespace-implementation
Version:        1.0.0
Summary:        OSGi Implementation namespace

%description namespace-implementation
The org.osgi.namespace.implementation module provides the OSGi
implementation namespace.

%package namespace-service
Version:        1.0.0
Summary:        OSGi Service namespace

%description namespace-service
The org.osgi.namespace.service module provides the OSGi service namespace.

%package resource
Version:        1.0.0
Summary:        OSGi Resource model

%description resource
The org.osgi.resource module provides the OSGi resource model.

%package service-cm
Version:        1.5.0
Summary:        OSGi Configuration Admin service API

%description service-cm
The Configuration Admin API allows OSGi bundles to publish, retrieve and
apply configuration managed by the OSGi framework.

%package service-component-annotations
Version:        1.5.0
Summary:        OSGi Declarative Services annotations

%description service-component-annotations
Build tools use the Declarative Services annotations to generate component
descriptions and service registrations for OSGi bundles.

%package service-coordinator
Version:        1.0.2
Summary:        OSGi Coordinator Service

%description service-coordinator
The org.osgi.service.coordinator module provides the OSGi coordinator service.

%package service-event
Version:        1.4.1
Summary:        OSGi Event Admin service API

%description service-event
The Event Admin service provides publish and subscribe interfaces for
synchronous and asynchronous delivery of OSGi events.

%package service-log
Version:        1.3.0
Summary:        OSGi Log Service

%description service-log
The org.osgi.service.log module provides the OSGi log service.

%package service-metatype
Version:        1.4.0
Summary:        OSGi Metatype Service

%description service-metatype
The org.osgi.service.metatype module provides the OSGi metatype service.

%package service-metatype-annotations
Version:        1.4.0
Summary:        OSGi Metatype annotations

%description service-metatype-annotations
The org.osgi.service.metatype.annotations module provides the OSGi
metatype annotations.

%package service-prefs
Version:        1.1.2
Summary:        OSGi Preferences service API

%description service-prefs
The Preferences service stores persistent system and user settings for
OSGi bundles.

%package service-repository
Version:        1.1.0
Summary:        OSGi Repository Service

%description service-repository
The org.osgi.service.repository module provides the OSGi repository service.

%package service-resolver
Version:        1.1.1
Summary:        OSGi Resolver Service

%description service-resolver
The org.osgi.service.resolver module provides the OSGi resolver service.

%package service-serviceloader
Version:        1.0.0
Summary:        OSGi Service Loader Mediator namespace

%description service-serviceloader
The org.osgi.service.serviceloader module provides the OSGi service loader
mediator namespace.

%package util-function
Version:        1.2.0
Summary:        OSGi Functional interfaces

%description util-function
The org.osgi.util.function module provides the OSGi functional interfaces.

%package util-promise
Version:        1.2.0
Summary:        OSGi Promises and deferred values

%description util-promise
The org.osgi.util.promise module provides the OSGi promises and deferred
values.

%package util-tracker
Version:        1.5.4
Summary:        OSGi Bundle and service trackers

%description util-tracker
The org.osgi.util.tracker module provides the OSGi bundle and service trackers.

%prep
%autosetup -c -T
cp -p %{SOURCE4} pom.xml
tar -xf %{SOURCE0} \
    osgi-r6-cmpn-spec-final/osgi.companion/legal/jar/LICENSE \
    osgi-r6-cmpn-spec-final/osgi.companion/legal/jar/about.html \
    osgi-r6-cmpn-spec-final/org.osgi.dto/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.framework/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.namespace.contract/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.namespace.extender/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.namespace.implementation/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.namespace.service/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.resource/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.service.cm/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.service.coordinator/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.service.log/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.service.repository/src/org/osgi \
    osgi-r6-cmpn-spec-final/org.osgi.service.serviceloader/src/org/osgi
tar -xf %{SOURCE1} \
    osgi-r7-cmpn-spec-final/osgi.companion/legal/jar/LICENSE \
    osgi-r7-cmpn-spec-final/osgi.companion/legal/jar/about.html \
    osgi-r7-cmpn-spec-final/org.osgi.service.metatype/src/org/osgi
tar -xf %{SOURCE2} \
    osgi-r8-core-final/osgi.companion/legal/jar/LICENSE \
    osgi-r8-core-final/osgi.companion/legal/jar/about.html \
    osgi-r8-core-final/org.osgi.service.resolver/src/org/osgi
tar -xf %{SOURCE3} \
    osgi-r8-cmpn-final/LICENSE \
    osgi-r8-cmpn-final/NOTICE \
    osgi-r8-cmpn-final/org.osgi.service.component/src/org/osgi/service/component/{annotations,AnyService.java,ComponentConstants.java} \
    osgi-r8-cmpn-final/org.osgi.service.event/src/org/osgi \
    osgi-r8-cmpn-final/org.osgi.service.prefs/src/org/osgi \
    osgi-r8-cmpn-final/org.osgi.util.function/src/org/osgi \
    osgi-r8-cmpn-final/org.osgi.util.promise/src/org/osgi \
    osgi-r8-cmpn-final/org.osgi.util.tracker/src/org/osgi

tar -xf %{SOURCE5} \
    osgi-r6-core-spec-final/org.osgi.dto/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.resource/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.framework/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.condpermadmin/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.packageadmin/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.permissionadmin/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.startlevel/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.url/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.util.tracker/src/org/osgi \
    osgi-r6-core-spec-final/osgi.companion/legal/LICENSE \
    osgi-r6-core-spec-final/osgi.companion/legal/about.html
tar -xf %{SOURCE6} \
    osgi-8.1.0.cmpn/org.osgi.annotation.versioning/src/org/osgi \
    osgi-8.1.0.cmpn/org.osgi.annotation.bundle/src/org/osgi \
    osgi-8.1.0.cmpn/org.osgi.service.jdbc/src/org/osgi \
    osgi-8.1.0.cmpn/LICENSE osgi-8.1.0.cmpn/NOTICE

# The annotation and Core JARs each combine several source directories.
mkdir -p osgi.annotation/src/main/java org.osgi.core/src/main/java
for module in org.osgi.annotation.versioning org.osgi.annotation.bundle; do
    cp -a "osgi-8.1.0.cmpn/$module/src/org" osgi.annotation/src/main/java/
done
install -Dpm 0644 osgi-8.1.0.cmpn/LICENSE osgi.annotation/src/main/resources/META-INF/LICENSE
cp -p %{SOURCE28} osgi.annotation/pom.xml
%mvn_package :osgi.annotation annotation
%mvn_file :osgi.annotation osgi-annotation/osgi.annotation

for module in org.osgi.dto org.osgi.resource org.osgi.framework \
        org.osgi.service.condpermadmin org.osgi.service.packageadmin \
        org.osgi.service.permissionadmin org.osgi.service.startlevel \
        org.osgi.service.url org.osgi.util.tracker; do
    cp -a "osgi-r6-core-spec-final/$module/src/org" org.osgi.core/src/main/java/
done
legal=osgi-r6-core-spec-final/osgi.companion/legal
install -Dpm 0644 "$legal/LICENSE" org.osgi.core/src/main/resources/META-INF/LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2014). All Rights Reserved./" \
    "$legal/about.html" > org.osgi.core/about.html
cp -p %{SOURCE29} org.osgi.core/pom.xml
%mvn_package :org.osgi.core core
%mvn_file :org.osgi.core osgi-core/org.osgi.core

# Populate the Maven layout without extracting any bundled binary artifacts.
prepare_bundle() {
    local bundle=$1 artifact=$2 tree=$3 year=$4 pom=$5 manifest=$6
    local java=$artifact/src/main/java resources=$artifact/src/main/resources
    local legal=$tree/osgi.companion/legal/jar
    mkdir -p "$java" "$resources"
    case "$artifact" in
        org.osgi.service.component.annotations)
            mkdir -p "$java/org/osgi/service/component"
            cp -a "$tree/org.osgi.service.component/src/org/osgi/service/component/annotations" \
                "$java/org/osgi/service/component/"
            ;;
        org.osgi.service.metatype.annotations)
            mkdir -p "$java/org/osgi/service/metatype"
            cp -a "$tree/org.osgi.service.metatype/src/org/osgi/service/metatype/annotations" \
                "$java/org/osgi/service/metatype/"
            ;;
        *)
            cp -a "$tree/$artifact/src/org" "$java/"
            ;;
    esac
    if [ "$artifact" = org.osgi.service.metatype ]; then
        rm -r "$java/org/osgi/service/metatype/annotations"
    fi
    if [ "$artifact" != org.osgi.service.cm ] && [ "$artifact" != org.osgi.service.jdbc ]; then
        mkdir -p "$resources/OSGI-OPT/src"
        cp -a "$java/org" "$resources/OSGI-OPT/src/"
    fi
    if [ "$year" = 2015 ]; then
        (cd "$java" && find org -name packageinfo -exec cp --parents -t ../resources {} +)
    fi
    if [ -f "$tree/NOTICE" ]; then
        mkdir -p "$resources/META-INF"
        cp -p "$tree/LICENSE" "$tree/NOTICE" "$resources/META-INF/"
    else
        local docs=$resources
        if [ "$artifact" = org.osgi.service.cm ]; then
            docs=$artifact
            install -Dpm 0644 "$legal/LICENSE" "$resources/META-INF/LICENSE"
        fi
        cp -p "$legal/LICENSE" "$docs/"
        sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, $year). All Rights Reserved./" \
            "$legal/about.html" > "$docs/about.html"
    fi
    cp -p "$pom" "$artifact/pom.xml"
    cp -p "$manifest" "$artifact/bundle.mf"
    %pom_add_plugin :maven-jar-plugin "$artifact" \
        '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
    %mvn_package ":$artifact" "$bundle"
    %mvn_file ":$artifact" "osgi-$bundle/$artifact"
}

prepare_bundle dto org.osgi.dto osgi-r6-cmpn-spec-final 2015 %{SOURCE10} %{SOURCE50}
prepare_bundle framework org.osgi.framework osgi-r6-cmpn-spec-final 2015 %{SOURCE11} %{SOURCE51}
prepare_bundle namespace-contract org.osgi.namespace.contract osgi-r6-cmpn-spec-final 2015 %{SOURCE12} %{SOURCE52}
prepare_bundle namespace-extender org.osgi.namespace.extender osgi-r6-cmpn-spec-final 2015 %{SOURCE13} %{SOURCE53}
prepare_bundle namespace-implementation org.osgi.namespace.implementation osgi-r6-cmpn-spec-final 2015 %{SOURCE14} %{SOURCE54}
prepare_bundle namespace-service org.osgi.namespace.service osgi-r6-cmpn-spec-final 2015 %{SOURCE15} %{SOURCE55}
prepare_bundle resource org.osgi.resource osgi-r6-cmpn-spec-final 2015 %{SOURCE16} %{SOURCE56}
prepare_bundle service-cm org.osgi.service.cm osgi-r6-cmpn-spec-final 2015 %{SOURCE17} %{SOURCE57}
prepare_bundle service-component-annotations org.osgi.service.component.annotations osgi-r8-cmpn-final 2021 %{SOURCE31} %{SOURCE71}
prepare_bundle service-coordinator org.osgi.service.coordinator osgi-r6-cmpn-spec-final 2015 %{SOURCE18} %{SOURCE58}
# Use the JDBC manifest generated by Bnd to avoid the Bundle Plugin cycle.
prepare_bundle service-jdbc org.osgi.service.jdbc osgi-8.1.0.cmpn 2022 %{SOURCE30} %{SOURCE70}
prepare_bundle service-event org.osgi.service.event osgi-r8-cmpn-final 2020 %{SOURCE32} %{SOURCE72}
prepare_bundle service-log org.osgi.service.log osgi-r6-cmpn-spec-final 2015 %{SOURCE19} %{SOURCE59}
prepare_bundle service-metatype org.osgi.service.metatype osgi-r7-cmpn-spec-final 2018 %{SOURCE20} %{SOURCE60}
prepare_bundle service-metatype-annotations org.osgi.service.metatype.annotations osgi-r7-cmpn-spec-final 2018 %{SOURCE21} %{SOURCE61}
prepare_bundle service-prefs org.osgi.service.prefs osgi-r8-cmpn-final 2020 %{SOURCE33} %{SOURCE73}
prepare_bundle service-repository org.osgi.service.repository osgi-r6-cmpn-spec-final 2015 %{SOURCE22} %{SOURCE62}
prepare_bundle service-resolver org.osgi.service.resolver osgi-r8-core-final 2020 %{SOURCE23} %{SOURCE63}
prepare_bundle service-serviceloader org.osgi.service.serviceloader osgi-r6-cmpn-spec-final 2015 %{SOURCE24} %{SOURCE64}
prepare_bundle util-function org.osgi.util.function osgi-r8-cmpn-final 2020 %{SOURCE25} %{SOURCE65}
prepare_bundle util-promise org.osgi.util.promise osgi-r8-cmpn-final 2020 %{SOURCE26} %{SOURCE66}
prepare_bundle util-tracker org.osgi.util.tracker osgi-r8-cmpn-final 2020 %{SOURCE27} %{SOURCE67}

# Maven can resolve a sibling module offline only at its reactor version.
# R6 and R7 POMs omit the annotation dependency.
for module in org.osgi.core org.osgi.dto org.osgi.framework org.osgi.resource \
        org.osgi.namespace.contract org.osgi.namespace.extender \
        org.osgi.namespace.implementation org.osgi.namespace.service \
        org.osgi.service.cm org.osgi.service.coordinator org.osgi.service.metatype \
        org.osgi.service.metatype.annotations org.osgi.service.repository \
        org.osgi.service.serviceloader; do
    %pom_add_dep org.osgi:osgi.annotation:8.1.0:provided "$module"
done
%pom_add_dep org.osgi:org.osgi.dto:1.0.0:provided org.osgi.framework
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.framework
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.namespace.contract
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.namespace.extender
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.namespace.implementation
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.namespace.service
%pom_add_dep org.osgi:org.osgi.dto:1.0.0:provided org.osgi.resource
%pom_add_dep org.osgi:org.osgi.core:6.0.0:provided org.osgi.service.cm
%pom_add_dep org.osgi:org.osgi.framework:1.8.0:provided org.osgi.service.coordinator
%pom_add_dep org.osgi:org.osgi.framework:1.8.0:provided org.osgi.service.log
%pom_add_dep org.osgi:org.osgi.framework:1.8.0:provided org.osgi.service.metatype
%pom_add_dep org.osgi:org.osgi.namespace.extender:1.0.1:provided org.osgi.service.metatype.annotations
%pom_add_dep org.osgi:org.osgi.namespace.implementation:1.0.0:provided org.osgi.service.metatype.annotations
%pom_add_dep org.osgi:org.osgi.service.metatype:1.4.0:provided org.osgi.service.metatype.annotations
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.service.repository
%pom_add_dep org.osgi:org.osgi.util.promise:1.2.0:provided org.osgi.service.repository
%pom_remove_dep org.osgi:osgi.core org.osgi.service.resolver
%pom_add_dep org.osgi:org.osgi.framework:1.8.0:provided org.osgi.service.resolver
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.service.resolver
%pom_add_dep org.osgi:org.osgi.resource:1.0.0:provided org.osgi.service.serviceloader
%pom_change_dep :org.osgi.util.function org.osgi:org.osgi.util.function:1.2.0 org.osgi.util.promise
# DS annotations use two types from the same source tree at compile time.
# Resolve them from source without adding runtime classes to the annotation JAR.
ds=org.osgi.service.component.annotations
%pom_add_plugin :maven-compiler-plugin "$ds" '
    <configuration>
      <implicit>none</implicit>
      <compilerArgs>
        <arg>-sourcepath</arg>
        <arg>${project.basedir}/../osgi-r8-cmpn-final/org.osgi.service.component/src</arg>
      </compilerArgs>
    </configuration>'
# The Condition service is used by the runtime, outside this bundle.
%pom_remove_dep :org.osgi.service.condition "$ds"
%pom_change_dep :org.osgi.util.function org.osgi:org.osgi.util.function:1.2.0 "$ds"
%pom_change_dep :org.osgi.util.promise org.osgi:org.osgi.util.promise:1.2.0 "$ds"
%pom_change_dep :org.osgi.service.component.annotations org.osgi:org.osgi.service.component.annotations:1.5.0 org.osgi.service.event
for module in "$ds" org.osgi.service.event org.osgi.service.prefs \
        org.osgi.service.resolver org.osgi.util.function org.osgi.util.promise org.osgi.util.tracker; do
    %pom_change_dep :osgi.annotation org.osgi:osgi.annotation:8.1.0 "$module"
done
%mvn_package :osgi-apis __noinstall

%files annotation -f .mfiles-annotation
%license osgi.annotation/src/main/resources/META-INF/LICENSE

%files core -f .mfiles-core
%doc org.osgi.core/about.html
%license org.osgi.core/src/main/resources/META-INF/LICENSE

%files service-jdbc -f .mfiles-service-jdbc
%license org.osgi.service.jdbc/src/main/resources/META-INF/LICENSE
%license org.osgi.service.jdbc/src/main/resources/META-INF/NOTICE

%files dto -f .mfiles-dto
%doc org.osgi.dto/src/main/resources/about.html
%license org.osgi.dto/src/main/resources/LICENSE

%files framework -f .mfiles-framework
%doc org.osgi.framework/src/main/resources/about.html
%license org.osgi.framework/src/main/resources/LICENSE

%files namespace-contract -f .mfiles-namespace-contract
%doc org.osgi.namespace.contract/src/main/resources/about.html
%license org.osgi.namespace.contract/src/main/resources/LICENSE

%files namespace-extender -f .mfiles-namespace-extender
%doc org.osgi.namespace.extender/src/main/resources/about.html
%license org.osgi.namespace.extender/src/main/resources/LICENSE

%files namespace-implementation -f .mfiles-namespace-implementation
%doc org.osgi.namespace.implementation/src/main/resources/about.html
%license org.osgi.namespace.implementation/src/main/resources/LICENSE

%files namespace-service -f .mfiles-namespace-service
%doc org.osgi.namespace.service/src/main/resources/about.html
%license org.osgi.namespace.service/src/main/resources/LICENSE

%files resource -f .mfiles-resource
%doc org.osgi.resource/src/main/resources/about.html
%license org.osgi.resource/src/main/resources/LICENSE

%files service-cm -f .mfiles-service-cm
%doc org.osgi.service.cm/about.html
%license org.osgi.service.cm/LICENSE

%files service-component-annotations -f .mfiles-service-component-annotations
%license org.osgi.service.component.annotations/src/main/resources/META-INF/LICENSE org.osgi.service.component.annotations/src/main/resources/META-INF/NOTICE

%files service-coordinator -f .mfiles-service-coordinator
%doc org.osgi.service.coordinator/src/main/resources/about.html
%license org.osgi.service.coordinator/src/main/resources/LICENSE

%files service-event -f .mfiles-service-event
%license org.osgi.service.event/src/main/resources/META-INF/LICENSE org.osgi.service.event/src/main/resources/META-INF/NOTICE

%files service-log -f .mfiles-service-log
%doc org.osgi.service.log/src/main/resources/about.html
%license org.osgi.service.log/src/main/resources/LICENSE

%files service-metatype -f .mfiles-service-metatype
%doc org.osgi.service.metatype/src/main/resources/about.html
%license org.osgi.service.metatype/src/main/resources/LICENSE

%files service-metatype-annotations -f .mfiles-service-metatype-annotations
%doc org.osgi.service.metatype.annotations/src/main/resources/about.html
%license org.osgi.service.metatype.annotations/src/main/resources/LICENSE

%files service-prefs -f .mfiles-service-prefs
%license org.osgi.service.prefs/src/main/resources/META-INF/LICENSE org.osgi.service.prefs/src/main/resources/META-INF/NOTICE

%files service-repository -f .mfiles-service-repository
%doc org.osgi.service.repository/src/main/resources/about.html
%license org.osgi.service.repository/src/main/resources/LICENSE

%files service-resolver -f .mfiles-service-resolver
%doc org.osgi.service.resolver/src/main/resources/about.html
%license org.osgi.service.resolver/src/main/resources/LICENSE

%files service-serviceloader -f .mfiles-service-serviceloader
%doc org.osgi.service.serviceloader/src/main/resources/about.html
%license org.osgi.service.serviceloader/src/main/resources/LICENSE

%files util-function -f .mfiles-util-function
%license org.osgi.util.function/src/main/resources/META-INF/LICENSE org.osgi.util.function/src/main/resources/META-INF/NOTICE

%files util-promise -f .mfiles-util-promise
%license org.osgi.util.promise/src/main/resources/META-INF/LICENSE org.osgi.util.promise/src/main/resources/META-INF/NOTICE

%files util-tracker -f .mfiles-util-tracker
%license org.osgi.util.tracker/src/main/resources/META-INF/LICENSE org.osgi.util.tracker/src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
