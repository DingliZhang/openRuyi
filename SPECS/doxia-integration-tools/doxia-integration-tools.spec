# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           doxia-integration-tools
Version:        1.11.1
Release:        %autorelease
Summary:        Integrate Doxia site models with Maven plugins
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/doxia-sitetools/
VCS:            git:https://github.com/apache/maven-doxia-sitetools.git
#!RemoteAsset:  sha256:b5d1e30d32129af3d026a1347efb2005824c44cf1674716a21692f4a7698057a
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-sitetools-%{version}-source-release.zip
# Site and skin fixtures for the file-backed test repository.
#!RemoteAsset:  sha256:98b53e184a19add9705bf0981aa0672dd18536a1cd86ff6937b93380574b3a8c
Source1:        https://archive.apache.org/dist/maven/skins/maven-default-skin-1.3-source-release.zip
#!RemoteAsset:  sha256:08ca8a4c044b22803de4859d0871db8daf6d786ae31d11ccea328c11e24c3ce2
Source2:        https://archive.apache.org/dist/maven/skins/maven-stylus-skin-1.5-source-release.zip
#!RemoteAsset:  sha256:cad40ac7b72a352411a55d11a11fbc98581a8021b2a51dacdb6366b511ff6bea
Source3:        https://maven.aliyun.com/repository/central/org/apache/maven/maven-site/1.0/maven-site-1.0-site.xml
# Build the upstream site tools with the distribution Maven APIs.
Patch2000:      2000-use-distribution-maven-api.patch
Patch2001:      2001-use-a-live-resolver-in-legacy-site-tests.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -pl :doxia-integration-tools -DjavaVersion=8 -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.apache.maven:maven-settings-builder)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-decoration-model) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-logging-api) = %{version}
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sitetools:pom:) = %{version}
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-file)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-i18n)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  unzip

%description
Doxia Integration Tools connects Maven project information with site
decoration, localization, navigation, skins and publication settings.

%prep
%autosetup -N -n doxia-sitetools-%{version}
sed -i 's/\r$//' pom.xml doxia-integration-tools/pom.xml \
    doxia-integration-tools/src/test/java/org/apache/maven/doxia/tools/SiteToolTest.java \
    doxia-integration-tools/src/test/java/org/apache/maven/doxia/tools/stubs/SiteToolMavenProjectStub.java
%autopatch -p1
install -Dpm 0644 LICENSE doxia-integration-tools/src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE doxia-integration-tools/src/main/resources/META-INF/NOTICE

# Maven Resolver uses real artifacts in a private file repository during tests.
skin_source=doxia-integration-tools/target/skin-sources
test_repository=doxia-integration-tools/target/offline-repository
install -d "$skin_source"
unzip -q %{SOURCE1} -d "$skin_source"
unzip -q %{SOURCE2} -d "$skin_source"
for skin in default stylus; do
    if [ "$skin" = default ]; then
        skin_version=1.3
    else
        skin_version=1.5
    fi
    skin_name=maven-$skin-skin
    skin_directory="$test_repository/org/apache/maven/skins/$skin_name/$skin_version"
    install -d "$skin_directory"
    skin_tree="$skin_source/$skin_name-$skin_version"
    jar --create --file "$skin_directory/$skin_name-$skin_version.jar" -C "$skin_tree/src/main/resources" .
    install -pm 0644 "$skin_tree/pom.xml" "$skin_directory/$skin_name-$skin_version.pom"
done
cat > "$test_repository/org/apache/maven/skins/maven-stylus-skin/maven-metadata.xml" <<'EOF'
<metadata>
  <groupId>org.apache.maven.skins</groupId>
  <artifactId>maven-stylus-skin</artifactId>
  <versioning>
    <release>1.5</release>
    <versions><version>1.5</version></versions>
  </versioning>
</metadata>
EOF
install -Dpm 0644 %{SOURCE3} "$test_repository/org/apache/maven/maven-site/1.0/maven-site-1.0-site.xml"

%check
jar tf doxia-integration-tools/target/%{name}-%{version}.jar > archive-entries
grep -Fx 'META-INF/plexus/components.xml' archive-entries
grep -Fx 'org/apache/maven/doxia/tools/DefaultSiteTool.class' archive-entries

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
