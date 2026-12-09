# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           slf4j2
Version:        2.0.17
Release:        %autorelease
Summary:        Simple Logging Facade for Java 2
License:        MIT
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:db0d08d8efa05ad19d174d747bd9d8e68dbb02b596812fe7b3a681656e346694
Source0:        %{maven_central_mirror}/org/slf4j/slf4j-api/%{version}/slf4j-api-%{version}-sources.jar
Source1:        slf4j-api.pom
#!RemoteAsset:  sha256:63962cb695376c541835ce130a9a734516c61628aafdb088db0241f0c9559ab2
Source2:        %{maven_central_mirror}/org/slf4j/jul-to-slf4j/%{version}/jul-to-slf4j-%{version}-sources.jar
Source3:        jul-to-slf4j.pom
Source4:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Version 2 of the Simple Logging Facade for Java, including the
java.util.logging bridge used by modern Java applications.

%prep
%autosetup -c -T
for module in slf4j-api jul-to-slf4j; do install -d "$module"; done
unzip -q %{SOURCE0} -d slf4j-api
unzip -q %{SOURCE2} -d jul-to-slf4j
cp -p %{SOURCE1} slf4j-api.pom
cp -p %{SOURCE3} jul-to-slf4j.pom
cp -p %{SOURCE4} LICENSE
for pom in *.pom; do
    %pom_remove_parent "$pom"
    sed -i 's|<artifactId>slf4j-api</artifactId>|<groupId>org.slf4j</groupId>\n  <artifactId>slf4j-api</artifactId>\n  <version>%{version}</version>|' "$pom"
    sed -i 's|<artifactId>jul-to-slf4j</artifactId>|<groupId>org.slf4j</groupId>\n  <artifactId>jul-to-slf4j</artifactId>\n  <version>%{version}</version>|' "$pom"
done

%build
install -d target slf4j-api/classes jul-to-slf4j/classes
find slf4j-api/org -type f -name '*.java' -print | LC_ALL=C sort > slf4j-api/sources
javac --release 8 -encoding UTF-8 -d slf4j-api/classes @slf4j-api/sources
cp -a slf4j-api/META-INF slf4j-api/classes/ 2>/dev/null || true
jar --create --file target/slf4j-api.jar -C slf4j-api/classes .
find jul-to-slf4j/org -type f -name '*.java' -print | LC_ALL=C sort > jul-to-slf4j/sources
javac --release 8 -encoding UTF-8 -cp target/slf4j-api.jar -d jul-to-slf4j/classes @jul-to-slf4j/sources
cp -a jul-to-slf4j/META-INF jul-to-slf4j/classes/ 2>/dev/null || true
jar --create --file target/jul-to-slf4j.jar -C jul-to-slf4j/classes .
%mvn_artifact slf4j-api.pom target/slf4j-api.jar
%mvn_artifact jul-to-slf4j.pom target/jul-to-slf4j.jar

%install
%mvn_install

%check
jar tf target/slf4j-api.jar | grep -Fx 'org/slf4j/Logger.class'
jar tf target/jul-to-slf4j.jar | grep -Fx 'org/slf4j/bridge/SLF4JBridgeHandler.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
