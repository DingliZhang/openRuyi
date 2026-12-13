# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-modules
Version:        2.3.0
Release:        %autorelease
Summary:        Modular class loading and execution environment for Java
License:        Apache-2.0
URL:            https://github.com/jboss-modules/jboss-modules
VCS:            git:https://github.com/jboss-modules/jboss-modules.git
#!RemoteAsset:  sha256:088ea126c3963853ef70355e8efeecc89e21d7d1d8fc9bf6e3cc046e40a77ef7
Source0:        https://codeload.github.com/jboss-modules/jboss-modules/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice::classes:)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.jboss.bridger:bridger)
BuildRequires:  mvn(org.jboss.shrinkwrap:shrinkwrap-api)
BuildRequires:  mvn(org.jboss.shrinkwrap:shrinkwrap-impl-base)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JBoss Modules implements a modular class loader and launcher for Java
applications, with explicit dependencies and isolated class paths.

%prep
%autosetup
%pom_remove_plugin :jacoco-maven-plugin
# Isolate both downloads from any previous local Maven cache.
sed -i 's|@{argLine}|-Djdk.net.hosts.file=${project.basedir}/test-hosts -Duser.home=${project.build.directory}/test-home|' pom.xml
echo '127.0.0.1 localhost' > test-hosts
# The module descriptor is in the main output directory. Keep Surefire
# on the module path instead of the parent's multi-release class path.
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]' '
  <executions><execution>
    <id>default-test</id>
    <configuration>
      <classesDirectory>${project.build.outputDirectory}</classesDirectory>
      <additionalClasspathElements combine.self="override"/>
      <reuseForks>false</reuseForks>
    </configuration>
  </execution></executions>'

# The two repository tests need separate downloads through the explicit URL
# and settings.xml. Serve packaged artifacts on loopback, including a
# classified Guice JAR for the two classifier requests.
guice_ver=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.inject:guice::classes:)')
junit_ver=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(junit:junit)')
api_ver=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.jboss.shrinkwrap:shrinkwrap-api)')
repo=src/test/resources/test/repo/test/maven
sed -i "s/org.jboss.resteasy:resteasy-jackson-provider:[^\"]*/junit:junit:$junit_ver/" "$repo/main/module.xml"
sed -i "s/org.jboss.resteasy:resteasy-jackson-provider:[^\"]*/org.jboss.shrinkwrap:shrinkwrap-api:$api_ver/" "$repo/non-main/module.xml"
sed -i "s/org.jboss.ws.cxf:jbossws-cxf-resources:[^\"]*/com.google.inject:guice:$guice_ver:classes/" "$repo"/*/module.xml
sed -i "s/xerces:xercesImpl:[^\"]*/junit:junit:$junit_ver/" "$repo/non-main/module.xml"
guice=repository/com/google/inject/guice/$guice_ver
install -d "$guice" "repository/junit/junit/$junit_ver" "repository/org/jboss/shrinkwrap/shrinkwrap-api/$api_ver"
cp -L %{_mavenpomdir}/google-guice/guice.pom "$guice/guice-$guice_ver.pom"
cp -L %{_javadir}/google-guice/guice-classes.jar "$guice/guice-$guice_ver-classes.jar"
for ext in pom jar; do
    if [ "$ext" = pom ]; then
        base=%{_mavenpomdir}
    else
        base=%{_javadir}
    fi
    cp -L "$base/junit.$ext" "repository/junit/junit/$junit_ver/junit-$junit_ver.$ext"
    cp -L "$base/shrinkwrap/shrinkwrap-api.$ext" \
        "repository/org/jboss/shrinkwrap/shrinkwrap-api/$api_ver/shrinkwrap-api-$api_ver.$ext"
done

%build -p
jwebserver -b 127.0.0.1 -p 0 -d "$PWD/repository" > server.log 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true; cat server.log' EXIT
for attempt in {1..100}; do
    url=$(sed -n 's/^URL //p' server.log)
    if [ -n "$url" ]; then break; fi
    sleep 0.1
done
test -n "$url"
tests=src/test/java/org/jboss/modules
sed -i -e "s|https://repository.jboss.org/.*\"|$url\"|" \
    -e 's|org/jboss/resteasy/plugins/providers/jackson/ResteasyJacksonProvider.class|org/junit/Test.class|' \
    "$tests/MavenResourceTest.java"
sed -i 's|org/jboss/resteasy/plugins/providers/jackson/ResteasyJacksonProvider.class|org/jboss/shrinkwrap/api/Archive.class|' \
    "$tests/MavenResource2Test.java"
sed -i "s|https://repository.jboss.org/nexus/content/groups/public/|$url|" \
    src/test/resources/org/jboss/modules/maven/jboss-settings.xml

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
