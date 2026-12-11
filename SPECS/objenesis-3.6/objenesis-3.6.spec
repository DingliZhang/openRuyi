# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond osgi_test 0

Name:           objenesis-3.6
Version:        3.6
Release:        %autorelease
Summary:        Versioned Objenesis library, test utilities, and TCK
License:        Apache-2.0
URL:            https://objenesis.org/
VCS:            git:https://github.com/easymock/objenesis.git
#!RemoteAsset:  sha256:3f85dd0af5bf5edc28cabb5148e4c3c37f54be9b32c86835078af64585745965
Source0:        https://github.com/easymock/objenesis/archive/refs/tags/%{version}.tar.gz#/objenesis-%{version}.tar.gz
Source1:        objenesis-main.mf
Source2:        objenesis-exotic.mf
Source3:        objenesis-test.mf
Source4:        main.NOTICE
Source5:        exotic.NOTICE
Source6:        test.NOTICE
Source7:        tck.NOTICE
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Djunit5.version=5.14.2

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
%if %{with osgi_test}
BuildRequires:  mvn(org.apache.felix:org.apache.felix.framework)
%endif

%description
Objenesis creates object instances without invoking their constructors.
This package provides the versioned 3.6 Maven artifacts used by EasyMock.

%prep
%autosetup -n objenesis-%{version}

# Keep the release reactor and use the local Maven lifecycle and test plugins.
%pom_remove_plugin -r com.keyboardsamurais.maven:maven-timestamp-plugin
%pom_remove_plugin -r com.mycila:license-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-remote-resources-plugin
%pom_remove_plugin -r org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin -r org.gaul:modernizer-maven-plugin

# The dependency solver can use the release bundle manifests without Bnd.
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_xpath_remove -r 'pom:archive/pom:manifestFile'
cp -p %{SOURCE1} main/bundle.mf
cp -p %{SOURCE2} exotic/bundle.mf
cp -p %{SOURCE3} test/bundle.mf
for module in main exotic test; do
    %pom_xpath_inject "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive" \
        '<manifestFile>bundle.mf</manifestFile>' "$module"
done
%pom_xpath_remove -r 'pom:archive/pom:index'
install -Dpm 0644 %{SOURCE4} main/src/main/resources/META-INF/NOTICE
install -Dpm 0644 %{SOURCE5} exotic/src/main/resources/META-INF/NOTICE
install -Dpm 0644 %{SOURCE6} test/src/main/resources/META-INF/NOTICE
install -Dpm 0644 %{SOURCE7} tck/src/main/resources/META-INF/NOTICE
for module in main exotic test tck; do
    install -Dpm 0644 LICENSE.txt "$module/src/main/resources/META-INF/LICENSE"
done
# Run the upstream JPMS application in check with the same VM arguments.
%pom_remove_plugin org.codehaus.mojo:exec-maven-plugin module-test

%if %{without osgi_test}
# The remaining upstream TCK tests and executable use the ordinary JVM.
%pom_remove_dep org.apache.felix:org.apache.felix.framework tck
%pom_add_plugin :maven-compiler-plugin tck '<configuration><testExcludes><testExclude>**/OsgiTest.java</testExclude></testExcludes></configuration>'
%endif

%mvn_package :objenesis-module-test __noinstall
%mvn_compat_version org.objenesis:* %{version}

%check
java --add-modules jdk.unsupported --add-opens java.base/java.util=org.objenesis \
    --module-path "main/target/objenesis-%{version}.jar:module-test/target/classes" \
    -m org.mymodule/org.mymodule.App
java -jar tck/target/objenesis-tck-%{version}.jar > tck/target/tck-results.txt
grep -F 'SUCCESSFUL: TCK tests passed' tck/target/tck-results.txt

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
