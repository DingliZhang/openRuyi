# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven Filtering needs this library in the standard build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-build-api
Version:        0.0.8
Release:        %autorelease
Summary:        Incremental build context for Maven plugins
License:        Apache-2.0
URL:            https://github.com/sonatype/plexus-build-api
#!RemoteAsset:  sha256:95d3266b4c7c5af9443bdd3e9dcfd38041b052b0f1e737eb31ee6da63b542346
Source0:        %{fedora_source}/plexus-build-api0.tar.zst/sha512/7932ad88969aa5a8e02ebf5c7f9bdc582dec3c0ed4a37d8221b401bc9c7f090c3a7360a5a4ae2e9012cdf863f10c3a4f3c5d596b210a2b070c1e19c6aebae249/plexus-build-api0.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
%endif

%prep
%autosetup -n downstream/plexus-build-api0 -p1
cp -p %{SOURCE1} .

%pom_remove_parent
%pom_change_dep :plexus-container-default org.eclipse.sisu:org.eclipse.sisu.plexus:1.0.0
%pom_remove_plugin -rf :maven-javadoc-plugin
%pom_remove_plugin :plexus-maven-plugin

# Register the default build context without the retired descriptor generator.
mkdir -p src/main/resources/META-INF/plexus
cat > src/main/resources/META-INF/plexus/components.xml <<'COMPONENTS'
<component-set>
  <components>
    <component>
      <role>org.sonatype.plexus.build.incremental.BuildContext</role>
      <role-hint>default</role-hint>
      <implementation>org.sonatype.plexus.build.incremental.DefaultBuildContext</implementation>
    </component>
  </components>
</component-set>
COMPONENTS

# The empty scanner has no results to sort.
sed -i '/public class EmptyScanner implements Scanner {/a\    public void setFilenameComparator(java.util.Comparator<String> comparator) {}' \
    src/main/java/org/sonatype/plexus/build/incremental/EmptyScanner.java
sed -i '/private static final class TestScanner implements Scanner {/a\    public void setFilenameComparator(java.util.Comparator<String> comparator) {}' \
    src/test/java/org/sonatype/plexus/build/incremental/test/TestIncrementalBuildContext.java

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%description
Incremental build context for Maven plugins.

#!RemoteAsset:  sha256:95d3266b4c7c5af9443bdd3e9dcfd38041b052b0f1e737eb31ee6da63b542346
Source0:        %{fedora_source}/plexus-build-api0.tar.zst/sha512/7932ad88969aa5a8e02ebf5c7f9bdc582dec3c0ed4a37d8221b401bc9c7f090c3a7360a5a4ae2e9012cdf863f10c3a4f3c5d596b210a2b070c1e19c6aebae249/plexus-build-api0.tar.zst
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt

%install
%mvn_install

%files -f .mfiles
%license LICENSE-2.0.txt
%changelog
%autochangelog
