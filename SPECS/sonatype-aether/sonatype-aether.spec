# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sonatype-aether
Version:        1.7
Release:        %autorelease
Summary:        Sonatype repository system used by Maven 3.0
License:        Apache-2.0
URL:            https://github.com/sonatype/sonatype-aether
VCS:            git:https://github.com/sonatype/sonatype-aether.git
#!RemoteAsset:  sha256:adbabedddedfad82dcb2b9bfaf9ac6db0ca8d1110d4c310e8324b412f4a69c1c
Source0:        https://codeload.github.com/sonatype/sonatype-aether/tar.gz/refs/tags/aether-%{version}#/%{name}-%{version}.tar.gz
Source1:        Apache-2.0.txt
# Build and test the release reactor with the distribution tools.
Patch2000:      2000-build-sonatype-aether-with-distribution-tools.patch
# Keep transfer listeners local to the test that registered them.
Patch2001:      2001-isolate-connector-test-listeners.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-file)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Sonatype Aether is the Maven 3.0 repository system. It provides the original
API, service-provider interface, repository implementation, file and Wagon
connectors, utilities and test framework.

%prep
%autosetup -N -n sonatype-aether-aether-%{version}
find . -name pom.xml -exec sed -i 's/\r$//' {} +
%autopatch -p1
install -pm 0644 %{SOURCE1} LICENSE
for module in aether-api aether-spi aether-util aether-impl aether-test-util aether-connector-file aether-connector-wagon; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
done

%check
jar tf aether-impl/target/aether-impl-%{version}.jar > archive-entries
grep -Fx 'META-INF/plexus/components.xml' archive-entries
grep -Fx 'org/sonatype/aether/impl/internal/DefaultRepositorySystem.class' archive-entries

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
