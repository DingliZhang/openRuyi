# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           caffeine
Version:        2.9.3
Release:        %autorelease
Summary:        In-memory caching library for Java
License:        Apache-2.0
URL:            https://github.com/ben-manes/caffeine
VCS:            git:https://github.com/ben-manes/caffeine.git
#!RemoteAsset:  sha256:038bee3ce339aeccda4aa82ae26f29e46cbbdd394155c810ed24995dd3ec40d6
Source0:        https://codeload.github.com/ben-manes/caffeine/tar.gz/refs/tags/v%{version}#/caffeine-v%{version}.tar.gz
#!RemoteAsset:  sha256:6fa4f1c10192806f8ef05b5d4be7bd9f5ce58b876f64364d4e90c3fc092323dc
Source1:        https://maven.aliyun.com/repository/central/com/github/ben-manes/%{name}/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  caffeine/pom.xml
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.squareup:javapoet)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.checkerframework:checker-qual)

%description
Caffeine provides in-memory caches with automatic loading, size limits,
time-based expiration, asynchronous refresh and statistics.

%prep
%autosetup -n %{name}-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} caffeine/pom.xml
# Keep both upstream JavaPoet generators. Skip their final formatting pass.
sed -i -e '/^import com.google.googlejavaformat/d' -e '/^    reformat();$/d' \
    -e '/^  private void reformat()/,/^  }$/d' \
    caffeine/src/javaPoet/java/com/github/benmanes/caffeine/cache/*FactoryGenerator.java

%pom_add_plugin :maven-jar-plugin caffeine '
  <configuration>
    <archive>
      <manifestEntries>
        <Automatic-Module-Name>com.github.benmanes.caffeine</Automatic-Module-Name>
        <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
        <Bundle-SymbolicName>com.github.ben-manes.caffeine</Bundle-SymbolicName>
        <Bundle-Version>%{version}</Bundle-Version>
        <Export-Package>com.github.benmanes.caffeine,com.github.benmanes.caffeine.base,com.github.benmanes.caffeine.cache,com.github.benmanes.caffeine.cache.stats</Export-Package>
        <Import-Package>sun.misc;resolution:=optional</Import-Package>
      </manifestEntries>
    </archive>
  </configuration>'

%build -p
# The Java 8 library accesses sun.misc.Unsafe, which is outside --release 8.
generator_cp=$(xmvn-resolve -c com.google.guava:guava com.squareup:javapoet \
    org.apache.commons:commons-lang3 org.checkerframework:checker-qual \
    com.google.errorprone:error_prone_annotations)
find caffeine/src/javaPoet/java -name '*.java' | sort > generators.list
javac -encoding UTF-8 -cp "$generator_cp" -d generators @generators.list
for generator in LocalCacheFactoryGenerator NodeFactoryGenerator; do
    java -cp "generators:caffeine/src/javaPoet/resources:$generator_cp" \
        com.github.benmanes.caffeine.cache."$generator" caffeine/src/main/java
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
