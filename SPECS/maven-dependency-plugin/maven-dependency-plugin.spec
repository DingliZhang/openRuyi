# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-dependency-plugin
Version:        3.6.1
Release:        %autorelease
Summary:        Maven plugin for processing project dependencies
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-dependency-plugin/
VCS:            git:https://github.com/apache/maven-dependency-plugin.git
#!RemoteAsset:  sha256:77e50babee8e8e00fe35954e79f168ad9addf392eb669f8d0973e67d786522e4
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
Patch0:         offline-resolver-tests.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:40)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-impl)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-file)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-http)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-artifact-transfer)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-analyzer)
BuildRequires:  mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-i18n)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.jetty:jetty-security)
BuildRequires:  mvn(org.eclipse.jetty:jetty-server)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)

%description
The Maven Dependency Plugin copies, unpacks, resolves, analyzes, and
reports on project dependencies.

%prep
%autosetup -N
# The Apache source release uses CRLF in Java sources.
find src/test/java -name "*.java" -exec sed -i 's/\r$//' {} +
%autopatch -p1
# Rebuild the test repository from two upstream integration test classes.
# Both file-based resolution and authenticated Jetty requests use it.
repo=src/test/resources/unit/get-test/repository/test/test/1.0
mkdir test-classes
javac -d test-classes \
    src/it/projects/analyze-testDependencyWithNonTestScope/src/main/java/hello/Hello.java \
    src/it/projects/used-dependencies/annotation/src/main/java/org/apache/maven/plugins/dependency/MySourceRetentionAnnotation.java
jar cf "$repo/test-1.0.jar" -C test-classes hello -C test-classes org
for file in "$repo"/test-1.0.{jar,pom}; do
    sha1sum "$file" | cut -d' ' -f1 > "$file.sha1"
done
for expected in src/test/resources/unit/list-test/testListClasses{,Not}Transitive.txt; do
    printf 'hello.Hello\norg.apache.maven.plugins.dependency.MySourceRetentionAnnotation\n' > "$expected"
done


# Use the current distribution Maven Resolver implementations of Aether.
%pom_change_dep org.apache.maven:maven-aether-provider org.apache.maven:maven-resolver-provider:any:provided
for artifact in api util; do
    %pom_change_dep "org.eclipse.aether:aether-$artifact" "org.apache.maven.resolver:maven-resolver-$artifact:any:provided"
done
for artifact in connector-basic transport-file transport-http; do
    %pom_change_dep "org.eclipse.aether:aether-$artifact" "org.apache.maven.resolver:maven-resolver-$artifact:any:test"
done

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
