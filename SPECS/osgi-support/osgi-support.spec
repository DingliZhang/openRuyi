# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           osgi-support
Version:        1.0
Release:        %autorelease
Summary:        OSGi core and resource locator APIs
License:        Apache-2.0 AND (EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:7ba9e87b75b85ffc163fb3a60b78a5eeec82cbb011fa97d049588ad1657177a5
Source0:        %{maven_central_mirror}/org/osgi/org.osgi.core/6.0.0/org.osgi.core-6.0.0-sources.jar
#!RemoteAsset:  sha256:603d0e07134189505c76a8c8d5d4451a91bf1327a05f1f5bcea09bad61bd507e
Source1:        %{maven_central_mirror}/org/glassfish/hk2/osgi-resource-locator/1.0.3/osgi-resource-locator-1.0.3-sources.jar
#!RemoteAsset:  sha256:6e1f002892b81cbe0647019b150c8a056efc1add565671a4f8af629b6cd2cc7b
Source2:        https://raw.githubusercontent.com/jakartaee/servlet/5.0.0/LICENSE.md
#!RemoteAsset:  sha256:9dd6798709f0c1a4108951153ce43d96777b1bcd5ea27a1d510bb60e5177e9bf
Source3:        %{maven_central_mirror}/org/osgi/org.osgi.annotation.versioning/1.1.2/org.osgi.annotation.versioning-1.1.2-sources.jar
#!RemoteAsset:  sha256:e6721114ac9c07c66b81cf917656b591aeccd42a23fb1942742b760546723d6b
Source4:        %{maven_central_mirror}/org/osgi/org.osgi.annotation.bundle/2.0.0/org.osgi.annotation.bundle-2.0.0-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
OSGi core API and the HK2 OSGi resource locator used by Jersey.
%prep
%autosetup -c -T
install -d osgi-core resource-locator annotation-versioning annotation-bundle
(cd osgi-core && unzip -q %{SOURCE0})
(cd resource-locator && unzip -q %{SOURCE1})
(cd annotation-versioning && unzip -q %{SOURCE3})
(cd annotation-bundle && unzip -q %{SOURCE4})
cp -p osgi-core/LICENSE LICENSE-osgi
cp -p %{SOURCE2} LICENSE-epl
cat > org.osgi.core.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.osgi</groupId><artifactId>org.osgi.core</artifactId><version>6.0.0</version><packaging>jar</packaging></project>
POM
cat > osgi-resource-locator.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.glassfish.hk2</groupId><artifactId>osgi-resource-locator</artifactId><version>1.0.3</version><packaging>jar</packaging></project>
POM
%build
compile_one() {
    module="$1"
    artifact="$2"
    install -d "target/$module-classes"
    find "$module" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "target/$module-sources"
    javac --release 11 -encoding UTF-8 -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/$artifact.jar" -C "target/$module-classes" .
}
compile_one annotation-versioning osgi-annotation-versioning
install -d target/annotation-bundle-classes
find annotation-bundle -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/annotation-bundle-sources
javac --release 11 -encoding UTF-8 -cp target/osgi-annotation-versioning.jar -d target/annotation-bundle-classes @target/annotation-bundle-sources
jar --create --file target/osgi-annotation-bundle.jar -C target/annotation-bundle-classes .
install -d target/osgi-core-classes
find osgi-core -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/osgi-core-sources
javac --release 11 -encoding UTF-8 -cp target/osgi-annotation-versioning.jar:target/osgi-annotation-bundle.jar -d target/osgi-core-classes @target/osgi-core-sources
jar --create --file target/org.osgi.core.jar -C target/osgi-core-classes .
install -d target/resource-locator-classes
find resource-locator -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/resource-locator-sources
javac --release 11 -encoding UTF-8 -cp target/org.osgi.core.jar -d target/resource-locator-classes @target/resource-locator-sources
jar --create --file target/osgi-resource-locator.jar -C target/resource-locator-classes .
%mvn_artifact org.osgi.core.pom target/org.osgi.core.jar
%mvn_artifact osgi-resource-locator.pom target/osgi-resource-locator.jar
%install
%mvn_install
%check
jar tf target/org.osgi.core.jar | grep -Fx 'org/osgi/framework/Bundle.class'
jar tf target/osgi-resource-locator.jar | grep -Fx 'org/glassfish/hk2/osgiresourcelocator/ResourceFinder.class'
%files -f .mfiles
%license LICENSE-osgi LICENSE-epl
%changelog
%autochangelog
