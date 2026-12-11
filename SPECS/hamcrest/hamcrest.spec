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
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
%if %{without tests}
BuildOption(build):  -f
%endif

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
cd hamcrest

# Adapt the published metadata for the source tree of the Gradle release.
install -pm 0644 %{SOURCE1} pom.xml
install -Dpm 0644 ../LICENSE src/main/resources/META-INF/LICENSE
%pom_xpath_inject pom:project '
<properties>
  <maven.compiler.release>8</maven.compiler.release>
  <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
</properties>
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
</build>'
%if %{with tests}
%pom_add_dep junit:junit:4.13.2:test
%pom_add_dep org.junit.jupiter:junit-jupiter-engine:5.10.3:test
%pom_add_dep org.junit.vintage:junit-vintage-engine:5.10.3:test
%pom_xpath_inject 'pom:dependency[pom:artifactId="junit-vintage-engine"]' '<exclusions><exclusion><groupId>org.hamcrest</groupId><artifactId>hamcrest-core</artifactId></exclusion></exclusions>'
%endif

%mvn_alias org.hamcrest:hamcrest org.hamcrest:hamcrest-all
%mvn_alias org.hamcrest:hamcrest org.hamcrest:hamcrest-core
%mvn_alias org.hamcrest:hamcrest org.hamcrest:hamcrest-library
%mvn_file org.hamcrest:hamcrest hamcrest-%{version} hamcrest

%build -p
cd hamcrest

%install -p
cd hamcrest

%check
java -cp hamcrest/target/hamcrest-%{version}.jar %{SOURCE2}

%files -f hamcrest/.mfiles
%doc CHANGES.md README.md
%license LICENSE

%changelog
%autochangelog
