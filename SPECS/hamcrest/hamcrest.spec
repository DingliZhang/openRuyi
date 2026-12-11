# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Enable the upstream tests once JUnit and both Surefire providers are built.
%bcond tests 0

Name:           hamcrest
Version:        3.0
Release:        %autorelease
Summary:        Matcher library for Java
License:        BSD-3-Clause
URL:            https://github.com/hamcrest/JavaHamcrest
#!RemoteAsset:  sha256:75f7a70e99b84ebfa21ed8003fd44df9920ec20b88015c5f3a388bceddc9907f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:4a04a68133bf32461f47b8a53c8ee9df4ce2f49a0dad9794bce8717bee5bac31
Source1:        https://maven.aliyun.com/repository/central/org/hamcrest/hamcrest/%{version}/hamcrest-%{version}.pom
Source2:        HamcrestSmoke.java
#!RemoteAsset:  sha256:d64c995b56da527d3e7e1866b9190d98bd10b986a77d8113ec4550799e385aa4
Source3:        https://maven.aliyun.com/repository/central/org/hamcrest/hamcrest-core/%{version}/hamcrest-core-%{version}.pom
#!RemoteAsset:  sha256:2e2640e47b4a88a2e727d3de43504a6089598d6542b7c88e9a4e6d4a7972386e
Source4:        https://maven.aliyun.com/repository/central/org/hamcrest/hamcrest-library/%{version}/hamcrest-library-%{version}.pom
Source5:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
%if %{without tests}
BuildOption(build):  -f
%endif
BuildOption(build):  -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
%if %{with tests}
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
%endif

%description
Hamcrest is a Java library for expressing test assertions. A matcher
describes an expected value and reports how the actual value differs.

%prep
%autosetup -n JavaHamcrest-%{version}

# Adapt the published metadata for all three JARs of the Gradle release.
install -pm 0644 %{SOURCE5} pom.xml
install -pm 0644 %{SOURCE1} hamcrest/pom.xml
install -pm 0644 %{SOURCE3} hamcrest-core/pom.xml
install -pm 0644 %{SOURCE4} hamcrest-library/pom.xml
for module in hamcrest hamcrest-core hamcrest-library; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
done

%pom_xpath_inject pom:project '
<build>
  <plugins>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId>
      <artifactId>maven-jar-plugin</artifactId>
      <version>any</version>
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>org.hamcrest</Automatic-Module-Name>
            <Implementation-Title>hamcrest</Implementation-Title>
            <Implementation-Vendor>hamcrest.org</Implementation-Vendor>
            <Implementation-Version>%{version}</Implementation-Version>
            <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
            <Bundle-Name>org.hamcrest</Bundle-Name>
            <Bundle-SymbolicName>org.hamcrest</Bundle-SymbolicName>
            <Bundle-License>BSD-3-Clause</Bundle-License>
            <Bundle-Version>%{version}.0</Bundle-Version>
            <Export-Package>org.hamcrest,org.hamcrest.beans,org.hamcrest.collection,org.hamcrest.comparator,org.hamcrest.core,org.hamcrest.internal,org.hamcrest.io,org.hamcrest.number,org.hamcrest.object,org.hamcrest.text,org.hamcrest.xml</Export-Package>
            <Import-Package>javax.xml.namespace;resolution:=optional,javax.xml.xpath;resolution:=optional,org.w3c.dom;resolution:=optional,java.beans,java.io,java.lang,java.lang.annotation,java.lang.reflect,java.math,java.nio.file,java.util,java.util.function,java.util.regex,java.util.stream</Import-Package>
          </manifestEntries>
        </archive>
      </configuration>
    </plugin>
  </plugins>
</build>' hamcrest

for component in core library; do
    %pom_xpath_inject pom:project "
<build>
  <plugins>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId>
      <artifactId>maven-jar-plugin</artifactId>
      <version>any</version>
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>org.hamcrest.$component.deprecated</Automatic-Module-Name>
            <Implementation-Title>hamcrest-$component</Implementation-Title>
            <Implementation-Vendor>hamcrest.org</Implementation-Vendor>
            <Implementation-Version>%{version}</Implementation-Version>
          </manifestEntries>
        </archive>
      </configuration>
    </plugin>
  </plugins>
</build>" "hamcrest-$component"
done

%if %{with tests}
%pom_add_dep junit:junit:4.13.2:test hamcrest
%pom_add_dep org.junit.jupiter:junit-jupiter-engine:5.10.3:test hamcrest
%pom_add_dep org.junit.vintage:junit-vintage-engine:5.10.3:test hamcrest
%pom_xpath_inject 'pom:dependency[pom:artifactId="junit-vintage-engine"]' '<exclusions><exclusion><groupId>org.hamcrest</groupId><artifactId>hamcrest-core</artifactId></exclusion></exclusions>' hamcrest
%endif

%mvn_package :hamcrest-reactor __noinstall
%mvn_file org.hamcrest:hamcrest hamcrest-%{version} hamcrest

%check
java -cp hamcrest/target/hamcrest-%{version}.jar %{SOURCE2}

for component in core library; do
    jar tf "hamcrest-$component/target/hamcrest-$component-%{version}.jar" \
        | grep -Fx "hamcrest-$component-is-deprecated.txt"
done

%files -f .mfiles
%doc CHANGES.md README.md
%license LICENSE

%changelog
%autochangelog
