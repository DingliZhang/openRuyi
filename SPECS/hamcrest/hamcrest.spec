# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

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
BuildArch:      noarch

BuildRequires:  javapackages-bootstrap

%description
Hamcrest is a Java library for expressing test assertions. A matcher
describes an expected value and reports how the actual value differs.

%prep
%autosetup -n JavaHamcrest-%{version}
cd hamcrest
cp -p %{SOURCE1} pom.xml
%pom_add_dep junit:junit::test
%pom_xpath_inject pom:project '
<build>
  <plugins>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId>
      <artifactId>maven-compiler-plugin</artifactId>
      <version>any</version>
      <configuration>
        <release>17</release>
      </configuration>
    </plugin>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId>
      <artifactId>maven-jar-plugin</artifactId>
      <version>any</version>
      <configuration>
        <archive>
          <manifestEntries>
            <Automatic-Module-Name>org.hamcrest</Automatic-Module-Name>
          </manifestEntries>
        </archive>
      </configuration>
    </plugin>
  </plugins>
</build>'

%mvn_alias org.hamcrest:hamcrest org.hamcrest:hamcrest-all
%mvn_alias org.hamcrest:hamcrest org.hamcrest:hamcrest-core
%mvn_alias org.hamcrest:hamcrest org.hamcrest:hamcrest-library

%build
cd hamcrest
%mvn_build -j

%install
cd hamcrest
%mvn_install

%files -f hamcrest/.mfiles
%doc CHANGES.md README.md
%license LICENSE

%changelog
%autochangelog
