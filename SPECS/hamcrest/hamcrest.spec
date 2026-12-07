# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Fetch build and test artifacts through the Maven Central mirror used by OBS.
%global maven_central_mirror https://maven.aliyun.com/repository/central
%global bnd_version 6.4.0
%global junit_platform_version 1.10.3

Name:           hamcrest
Version:        3.0
Release:        %autorelease
Summary:        Matcher library for Java
License:        BSD-3-Clause
URL:            https://github.com/hamcrest/JavaHamcrest
VCS:            git:https://github.com/hamcrest/JavaHamcrest.git
#!RemoteAsset:  sha256:75f7a70e99b84ebfa21ed8003fd44df9920ec20b88015c5f3a388bceddc9907f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:af4476a84125efdc9378e8ce1fb47869c5521586447555020c95cf3d4a970a7b
Source1:        %{maven_central_mirror}/biz/aQute/bnd/biz.aQute.bnd/%{bnd_version}/biz.aQute.bnd-%{bnd_version}.jar
#!RemoteAsset:  sha256:1455afad75d4eb4f44b493febc4a1bc32bc5f02eb25679361abd55e0f6421050
Source2:        %{maven_central_mirror}/org/junit/platform/junit-platform-console-standalone/%{junit_platform_version}/junit-platform-console-standalone-%{junit_platform_version}.jar

BuildArch:      noarch
BuildRequires:  java-devel

Requires:       java-headless

%description
Hamcrest is a Java library for expressing test assertions. A matcher
describes an expected value and reports how the actual value differs.

%prep
%autosetup -n JavaHamcrest-%{version}

%build
mkdir -p build-rpm/classes/META-INF
find hamcrest/src/main/java -name '*.java' | LC_ALL=C sort > build-rpm/main.sources
javac --release 17 -encoding UTF-8 -proc:none -d build-rpm/classes @build-rpm/main.sources
cp LICENSE build-rpm/classes/META-INF/
jar --create --file build-rpm/classes.jar -C build-rpm/classes .

# Use the same OSGi bundle metadata as the upstream build.
cat > build-rpm/hamcrest.bnd <<'EOF'
Automatic-Module-Name: org.hamcrest
Bundle-Name: org.hamcrest
Bundle-SymbolicName: org.hamcrest
Bundle-Version: %{version}.0
Bundle-License: BSD-3-Clause
Implementation-Title: hamcrest
Implementation-Vendor: hamcrest.org
Implementation-Version: %{version}
Export-Package: org.hamcrest.*;version="%{version}.0"
Import-Package: javax.xml.namespace;resolution:=optional,javax.xml.xpath;resolution:=optional,org.w3c.dom;resolution:=optional,*
-reproducible: true
EOF
java -jar %{SOURCE1} wrap -p build-rpm/hamcrest.bnd -o build-rpm/hamcrest.jar build-rpm/classes.jar

%install
install -Dpm 0644 build-rpm/hamcrest.jar %{buildroot}%{_datadir}/java/hamcrest-%{version}.jar
ln -s hamcrest-%{version}.jar %{buildroot}%{_datadir}/java/hamcrest.jar

%check
mkdir -p build-rpm/tests
find hamcrest/src/test/java -name '*.java' | LC_ALL=C sort > build-rpm/test.sources
test_cp="build-rpm/hamcrest.jar:%{SOURCE2}"
javac --release 17 -encoding UTF-8 -proc:none -cp "$test_cp" -d build-rpm/tests @build-rpm/test.sources
java -cp "$test_cp:build-rpm/tests" org.junit.platform.console.ConsoleLauncher execute \
    --scan-class-path=build-rpm/tests --fail-if-no-tests --disable-banner

%files
%doc README.md CHANGES.md
%license LICENSE
%{_datadir}/java/hamcrest-%{version}.jar
%{_datadir}/java/hamcrest.jar

%changelog
%autochangelog
