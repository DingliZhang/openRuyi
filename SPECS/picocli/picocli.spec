# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           picocli
Version:        4.7.7
Release:        %autorelease
Summary:        Java command line parser and help generator
License:        Apache-2.0
URL:            https://picocli.info/
#!RemoteAsset:  sha256:8e02dd2d4582103e7020e10e3cb1188d9e7f9b281806c0a76a7ef6d1fdf64c25
Source0:        https://codeload.github.com/remkop/picocli/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:1b18d363134df66631d2b9f7475068d734225ba389cdf9082a1bd8bda90d57d3
Source1:        https://maven.aliyun.com/repository/central/info/picocli/picocli/%{version}/picocli-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
# System Rules uses the security manager to intercept System.exit in tests.
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8 -Djvm=%{_jvmdir}/java-21-openjdk/bin/java -DargLine=-Djava.security.manager=allow

BuildRequires:  maven-local
BuildRequires:  java-21-openjdk-headless
BuildRequires:  mvn(com.github.stefanbirkner:system-rules)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(pl.pragmatists:JUnitParams)

%description
Picocli supports annotated and programmatic command line interfaces,
nested subcommands, ANSI help and shell completion.

%prep
%autosetup
# The root POM in the Gradle tree is for an old preview release.
cp -p %{SOURCE1} pom.xml
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <_include>bnd.bnd</_include>
        <Bundle-SymbolicName>picocli</Bundle-SymbolicName>
        <Specification-Title>picocli</Specification-Title>
        <Specification-Vendor>Remko Popma</Specification-Vendor>
        <Specification-Version>%{version}</Specification-Version>
        <Implementation-Title>picocli</Implementation-Title>
        <Implementation-Vendor>Remko Popma</Implementation-Vendor>
        <Implementation-Version>%{version}</Implementation-Version>
        <Main-Class>picocli.AutoComplete</Main-Class>
      </instructions>
    </configuration>'

# Preserve the separate test runs from Gradle. The Java 8 suite changes
# the static tracer and must not affect tests of the default trace stream.
(cd picocli-tests-java8/src/test/java && find picocli -name '*.java' | sort) > java8-tests
cp -r picocli-tests-java8/src/test/java/picocli/. src/test/java/picocli/
%pom_add_dep com.github.stefanbirkner:system-rules:any:test
%pom_add_dep junit:junit:any:test
%pom_add_dep org.fusesource.jansi:jansi:any:test
%pom_add_dep org.hamcrest:hamcrest:any:test
%pom_add_dep pl.pragmatists:JUnitParams:any:test
# Include regression tests named after their issue numbers.
%pom_add_plugin :maven-surefire-plugin . '
    <dependencies>
      <dependency>
        <groupId>org.apache.maven.surefire</groupId>
        <artifactId>surefire-junit4</artifactId>
        <version>SYSTEM</version>
      </dependency>
    </dependencies>
    <executions>
      <execution>
        <id>default-test</id>
        <configuration>
          <includes><include>**/*.java</include></includes>
          <excludesFile>java8-tests</excludesFile>
        </configuration>
      </execution>
      <execution>
        <id>picocli-tests-java8</id>
        <goals><goal>test</goal></goals>
        <configuration><includesFile>java8-tests</includesFile></configuration>
      </execution>
    </executions>'

%build -a
javac --release 9 --module-version %{version} \
    --patch-module info.picocli=target/classes \
    -d target/module-info/META-INF/versions/9 src/main/java9/module-info.java
echo 'Multi-Release: true' > target/module-info.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/module-info.mf \
    -C target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md RELEASE-NOTES.md
%license LICENSE

%changelog
%autochangelog
