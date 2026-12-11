# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global bundled_aether_version 0.9.0.M2

Name:           maven-artifact-transfer
Version:        0.13.1
Release:        %autorelease
Summary:        Artifact resolution, installation and deployment for Maven
License:        Apache-2.0 AND EPL-1.0
URL:            https://maven.apache.org/shared/maven-artifact-transfer/
VCS:            git:https://github.com/apache/maven-artifact-transfer.git
#!RemoteAsset:  sha256:e65f0a33059442f259fa4a924412ff050268d6272239be2bcc4c49aae7a48776
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip
# Source of the Eclipse Aether helper classes embedded in the upstream release.
#!RemoteAsset:  sha256:a1533d60307bf7ab22fafd0cde5c9b9f603ede347724a39958684eb7a0c9f92a
Source1:        https://maven.aliyun.com/repository/central/org/eclipse/aether/aether-util/%{bundled_aether_version}/aether-util-%{bundled_aether_version}-sources.jar
#!RemoteAsset:  sha256:f3d8dc494be2e7ea9cd31ac2fb902e35dce7ff8181b9b30d05861b47c339cb25
Source2:        https://raw.githubusercontent.com/spdx/license-list-data/v3.27.0/text/EPL-1.0.txt
# Source of the original filter adapter for the Sonatype backend.
#!RemoteAsset:  sha256:cbee880b04563b4b4164c079d2a6f0357c9513adf454f7e512e63e90c9c481b2
Source3:        https://archive.apache.org/dist/maven/shared/maven-common-artifact-filters-3.1.0-source-release.zip
# Source of the Maven 3.0 artifact converters and legacy integration fixtures.
#!RemoteAsset:  sha256:12a3f4b8fdc7e9051f46b3934204af481dec99d2bdface0c30f02318ce5ee2e4
Source4:        https://codeload.github.com/apache/maven/tar.gz/refs/tags/maven-3.0#/apache-maven-3.0.tar.gz
# Keep both Aether implementations and build the bundled helpers from source.
Patch2000:      2000-build-with-distribution-resolver.patch
Patch2001:      2001-support-the-current-maven-repository-interface.patch
Patch2002:      2002-exercise-legacy-repository-operations-on-maven-3.9.patch
Patch2003:      2003-adapt-the-legacy-test-provider-model-resolver.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -DjavaVersion=8 -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:34)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.aether:aether-api) = 1.7
BuildRequires:  mvn(org.sonatype.aether:aether-impl) = 1.7
BuildRequires:  mvn(org.sonatype.aether:aether-util) = 1.7
BuildRequires:  unzip

%description
Maven Artifact Transfer provides dependency collection and artifact
resolution, installation and deployment services. It supports both
Sonatype Aether and the Eclipse Aether API used by Maven Resolver.

%prep
%autosetup -N
sed -i 's/\r$//' pom.xml \
    src/main/java/org/apache/maven/shared/transfer/{collection,dependencies/collect}/internal/Maven3{0,1}ArtifactRepositoryAdapter.java \
    src/main/java/org/apache/maven/shared/transfer/dependencies/resolve/internal/Maven30DependencyResolver.java \
    src/main/java/org/apache/maven/shared/transfer/repository/internal/Maven30RepositoryManager.java \
    src/test/java/org/apache/maven/shared/transfer/artifact/install/internal/Maven30ArtifactInstallerTest.java \
    src/test/java/org/apache/maven/shared/transfer/repository/internal/Maven30RepositoryManagerTest.java
%autopatch -M 2002 -p1
unzip -q %{SOURCE1} 'org/eclipse/aether/util/artifact/SubArtifact.java' \
    'org/eclipse/aether/util/filter/*.java' -d src/main/java
transfer_package=org/apache/maven/shared/transfer/dependencies/resolve/internal
install -d "src/main/java/$transfer_package" "src/test/java/$transfer_package"
unzip -jq %{SOURCE3} '*/src/main/java/*/SonatypeAetherFilterTransformer.java' \
    '*/src/main/java/*/SonatypeAetherNode.java' -d "src/main/java/$transfer_package"
unzip -jq %{SOURCE3} '*/src/test/java/*/SonatypeAetherFilterTransformerTest.java' -d "src/test/java/$transfer_package"
sed -i 's/^package org\.apache\.maven\.shared\.artifact\.filter\.resolve\.transform;/package org.apache.maven.shared.transfer.dependencies.resolve.internal;/' \
    "src/main/java/$transfer_package/"SonatypeAether*.java "src/test/java/$transfer_package/SonatypeAetherFilterTransformerTest.java"
legacy_converters=org/apache/maven/shared/transfer/internal/sonatype
legacy_provider=org/apache/maven/shared/transfer/test/sonatype
install -d "src/main/java/$legacy_converters" "src/test/java/$legacy_provider"
tar -xOf %{SOURCE4} maven-maven-3.0/maven-core/src/main/java/org/apache/maven/RepositoryUtils.java \
    | sed 's/^package org.apache.maven;/package org.apache.maven.shared.transfer.internal.sonatype;/' \
    > "src/main/java/$legacy_converters/RepositoryUtils.java"
find src/main/java -name 'Maven30*.java' -exec sed -i \
    's/^import org.apache.maven.RepositoryUtils;/import org.apache.maven.shared.transfer.internal.sonatype.RepositoryUtils;/' {} +
tar -xf %{SOURCE4} --strip-components=10 -C "src/test/java/$legacy_provider" \
    --wildcards 'maven-maven-3.0/maven-aether-provider/src/main/java/org/apache/maven/repository/internal/*.java'
sed -i 's/^package org.apache.maven.repository.internal;/package org.apache.maven.shared.transfer.test.sonatype;/' \
    "src/test/java/$legacy_provider/"*.java
%patch -P 2003 -p1
sed -i 's/repositorySystem = lookup( RepositorySystem.class );/repositorySystem = new org.apache.maven.shared.transfer.test.sonatype.DefaultServiceLocator().getService( RepositorySystem.class );/' \
    src/test/java/org/apache/maven/shared/transfer/artifact/install/internal/Maven30ArtifactInstallerTest.java \
    src/test/java/org/apache/maven/shared/transfer/repository/internal/Maven30RepositoryManagerTest.java
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE
install -Dpm 0644 %{SOURCE2} src/main/resources/META-INF/EPL-1.0.txt

%check
jar tf target/%{name}-%{version}.jar > archive-entries
grep -Fx 'META-INF/plexus/components.xml' archive-entries
grep -Fx 'org/eclipse/aether/util/artifact/SubArtifact.class' archive-entries
grep -Fx 'org/eclipse/aether/util/filter/DependencyFilterUtils.class' archive-entries

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE src/main/resources/META-INF/EPL-1.0.txt

%changelog
%autochangelog
