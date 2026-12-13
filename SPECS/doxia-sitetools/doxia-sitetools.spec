# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           doxia-sitetools
Version:        1.11.1
Release:        %autorelease
Summary:        Maven Doxia site models and rendering tools
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/doxia-sitetools/
VCS:            git:https://github.com/apache/maven-doxia-sitetools.git
#!RemoteAsset:  sha256:b5d1e30d32129af3d026a1347efb2005824c44cf1674716a21692f4a7698057a
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-sitetools-%{version}-source-release.zip
#!RemoteAsset:  sha256:98b53e184a19add9705bf0981aa0672dd18536a1cd86ff6937b93380574b3a8c
Source1:        https://archive.apache.org/dist/maven/skins/maven-default-skin-1.3-source-release.zip
#!RemoteAsset:  sha256:08ca8a4c044b22803de4859d0871db8daf6d786ae31d11ccea328c11e24c3ce2
Source2:        https://archive.apache.org/dist/maven/skins/maven-stylus-skin-1.5-source-release.zip
#!RemoteAsset:  sha256:cad40ac7b72a352411a55d11a11fbc98581a8021b2a51dacdb6366b511ff6bea
Source3:        https://maven.aliyun.com/repository/central/org/apache/maven/maven-site/1.0/maven-site-1.0-site.xml
Patch2000:      2000-build-model-archives-offline.patch
Patch2001:      2001-backport-velocity-2.patch
Patch2002:      2002-test-with-distribution-maven.patch
Patch2003:      2003-use-distribution-maven-api.patch
Patch2004:      2004-use-a-live-resolver-in-legacy-site-tests.patch

BuildArch:      noarch

# Modello needs the Dependency Plugin, which needs Doxia site rendering.
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-core)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-logging-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xdoc)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xhtml)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-module-xhtml5)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-file)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.apache.maven:maven-settings-builder)
BuildRequires:  mvn(org.apache.velocity.tools:velocity-tools-generic)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-i18n)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires:  unzip

%description
Doxia Sitetools models describe Maven site navigation, branding, layout, and
skin requirements. They include XML readers, writers, and inheritance support.

%package -n doxia-site-renderer
Summary:        Render Doxia documents and site skins to HTML

%description -n doxia-site-renderer
The Doxia Site Renderer merges Doxia documents with Velocity templates,
decoration, site skins and localization resources to generate HTML pages.

%package -n doxia-integration-tools
Summary:        Integrate Doxia site models with Maven plugins

%description -n doxia-integration-tools
Doxia Integration Tools connects Maven project information with site
decoration, localization, navigation, skins and publication settings.

%prep
%autosetup -N
sed -i 's/\r$//' pom.xml doxia-{decoration-model,skin-model,site-renderer,integration-tools}/pom.xml \
    doxia-site-renderer/src/main/java/org/apache/maven/doxia/siterenderer/SkinResourceLoader.java \
    doxia-integration-tools/src/test/java/org/apache/maven/doxia/tools/SiteToolTest.java \
    doxia-integration-tools/src/test/java/org/apache/maven/doxia/tools/stubs/SiteToolMavenProjectStub.java
%autopatch -p1
for module in doxia-decoration-model doxia-skin-model doxia-site-renderer doxia-integration-tools; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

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

%mvn_package :doxia-site-renderer renderer
%mvn_file :doxia-site-renderer doxia-site-renderer/doxia-site-renderer
%mvn_package :doxia-integration-tools integration
%mvn_file :doxia-integration-tools doxia-integration-tools/doxia-integration-tools

%build
# Only the model generators require the bootstrap Maven environment.
%{?jpb_env} xmvn -B -o -pl :doxia-decoration-model,:doxia-skin-model \
    -Dmaven.consumer.pom=false generate-sources
for module in doxia-decoration-model doxia-skin-model; do
    %pom_remove_plugin :modello-maven-plugin "$module"
    mkdir -p "$module/src/main/java"
    cp -pr "$module/target/generated-sources/modello/." "$module/src/main/java/"
done

# Compile all modules and run the upstream tests with the distribution plugins.
%undefine jpb_env
%mvn_build -j -- -pl :doxia-decoration-model,:doxia-skin-model,:doxia-site-renderer,:doxia-integration-tools \
    -am -DjavaVersion=8 -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files -n doxia-site-renderer -f .mfiles-renderer
%doc README.md
%license LICENSE NOTICE

%files -n doxia-integration-tools -f .mfiles-integration
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
