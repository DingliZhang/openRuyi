# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           caffeine
Version:        3.3.1
Release:        %autorelease
Summary:        In-memory caching library for Java
License:        Apache-2.0
URL:            https://github.com/ben-manes/caffeine
VCS:            git:https://github.com/ben-manes/caffeine.git
#!RemoteAsset:  sha256:b27bdcb637056eb5a1def448eb470edbaa5e1d78335b9e08fa85d7a933846397
Source0:        https://codeload.github.com/ben-manes/caffeine/tar.gz/refs/tags/v%{version}#/caffeine-v%{version}.tar.gz
#!RemoteAsset:  sha256:b511f0cbd2971826561342268f25f7a68b7899a3a77202a36c998e55e166d3e7
Source1:        https://maven.aliyun.com/repository/central/com/github/ben-manes/%{name}/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  caffeine/pom.xml
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.palantir.javapoet:javapoet)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Caffeine provides in-memory caches with automatic loading, size limits,
time-based expiration, asynchronous refresh and statistics.

%prep
%autosetup -n %{name}-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} caffeine/pom.xml
%pom_add_plugin :maven-jar-plugin caffeine '
  <configuration>
    <archive>
      <manifestEntries>
        <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
        <Bundle-SymbolicName>com.github.ben-manes.caffeine</Bundle-SymbolicName>
        <Bundle-Version>%{version}</Bundle-Version>
        <Export-Package>com.github.benmanes.caffeine.cache,com.github.benmanes.caffeine.cache.stats</Export-Package>
      </manifestEntries>
    </archive>
  </configuration>'

%build -p
generator_cp=$(xmvn-resolve -c com.google.guava:guava com.palantir.javapoet:javapoet \
    org.apache.commons:commons-lang3 org.jspecify:jspecify com.github.spotbugs:spotbugs-annotations \
    com.google.errorprone:error_prone_annotations)
find caffeine/src/javaPoet/java -name '*.java' | sort > generators.list
javac -encoding UTF-8 -cp "$generator_cp" -d generators @generators.list
# Each generator clears its output directory before writing sources.
for generator in LocalCacheFactoryGenerator NodeFactoryGenerator; do
    java -cp "generators:caffeine/src/javaPoet/resources:$generator_cp" \
        com.github.benmanes.caffeine.cache."$generator" "generated/$generator"
    cp -a "generated/$generator/." caffeine/src/main/java/
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
