# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jakarta-ee-apis
Version:        1.0
Release:        %autorelease
Summary:        Jakarta EE API artifacts used by Jersey
License:        Apache-2.0 AND (EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0) AND (EPL-2.0 OR EDL-1.0)
URL:            https://jakarta.ee/
#!RemoteAsset:  sha256:44f4c73fda69f8b7d87136f0f789f042f54e8ff506d40aa126199baf3752d1c9
Source0:        %{maven_central_mirror}/jakarta/inject/jakarta.inject-api/2.0.1/jakarta.inject-api-2.0.1-sources.jar
#!RemoteAsset:  sha256:4b8abc5d33e33ad0cc53588532dafece90135cc83629429534af1c0900747094
Source1:        %{maven_central_mirror}/jakarta/annotation/jakarta.annotation-api/2.1.1/jakarta.annotation-api-2.1.1-sources.jar
#!RemoteAsset:  sha256:77df917738f0f91718dfc5456d1f2b5aaa6326f3bf3bdf5606cf64f6c0512689
Source2:        %{maven_central_mirror}/jakarta/validation/jakarta.validation-api/3.0.2/jakarta.validation-api-3.0.2-sources.jar
#!RemoteAsset:  sha256:0d9117c059fc79756a67c92d4a5b33f49b35b4ab39ac6002ba7dd0dc5582a64d
Source3:        %{maven_central_mirror}/jakarta/persistence/jakarta.persistence-api/3.1.0/jakarta.persistence-api-3.1.0-sources.jar
Source4:        LICENSE-apache
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Selected Jakarta EE API artifacts required by Jersey 3. Each artifact is
compiled independently from its upstream source jar.
%prep
%autosetup -c -T
install -d inject
(cd inject && unzip -q %{SOURCE0})
cp -p inject/META-INF/LICENSE.txt LICENSE-inject
cp -p inject/META-INF/NOTICE.md NOTICE-inject 2>/dev/null || true
cat > jakarta.inject-api.pom <<'POMinject'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.inject</groupId><artifactId>jakarta.inject-api</artifactId><version>2.0.1</version><packaging>jar</packaging></project>
POMinject
install -d annotation
(cd annotation && unzip -q %{SOURCE1})
cp -p annotation/META-INF/LICENSE.md LICENSE-annotation 2>/dev/null || true
cp -p annotation/META-INF/NOTICE.md NOTICE-annotation 2>/dev/null || true
cat > jakarta.annotation-api.pom <<'POMannotation'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.annotation</groupId><artifactId>jakarta.annotation-api</artifactId><version>2.1.1</version><packaging>jar</packaging></project>
POMannotation
install -d validation
(cd validation && unzip -q %{SOURCE2})
cp -p %{SOURCE4} LICENSE-validation
cp -p validation/META-INF/NOTICE.md NOTICE-validation 2>/dev/null || true
cat > jakarta.validation-api.pom <<'POMvalidation'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.validation</groupId><artifactId>jakarta.validation-api</artifactId><version>3.0.2</version><packaging>jar</packaging></project>
POMvalidation
install -d persistence
(cd persistence && unzip -q %{SOURCE3})
cp -p persistence/META-INF/LICENSE.md LICENSE-persistence 2>/dev/null || true
cp -p persistence/META-INF/NOTICE.md NOTICE-persistence 2>/dev/null || true
cat > jakarta.persistence-api.pom <<'POMpersistence'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.persistence</groupId><artifactId>jakarta.persistence-api</artifactId><version>3.1.0</version><packaging>jar</packaging></project>
POMpersistence
%build
compile_one() {
    module="$1"
    artifact="$2"
    install -d "target/$module-classes"
    find "$module" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "target/$module-sources"
    javac --release 11 -encoding UTF-8 -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/$artifact.jar" -C "target/$module-classes" .
}
compile_one inject jakarta.inject-api
%mvn_artifact jakarta.inject-api.pom target/jakarta.inject-api.jar
compile_one annotation jakarta.annotation-api
%mvn_artifact jakarta.annotation-api.pom target/jakarta.annotation-api.jar
compile_one validation jakarta.validation-api
%mvn_artifact jakarta.validation-api.pom target/jakarta.validation-api.jar
compile_one persistence jakarta.persistence-api
%mvn_artifact jakarta.persistence-api.pom target/jakarta.persistence-api.jar
%install
%mvn_install
%check
jar tf target/jakarta.inject-api.jar | grep -Fx 'jakarta/inject/Inject.class'
jar tf target/jakarta.annotation-api.jar | grep -Fx 'jakarta/annotation/Priority.class'
jar tf target/jakarta.validation-api.jar | grep -Fx 'jakarta/validation/ValidationException.class'
jar tf target/jakarta.persistence-api.jar | grep -Fx 'jakarta/persistence/EntityManagerFactory.class'
%files -f .mfiles
%license LICENSE-inject
%license LICENSE-annotation
%license LICENSE-validation
%license LICENSE-persistence
%changelog
%autochangelog
