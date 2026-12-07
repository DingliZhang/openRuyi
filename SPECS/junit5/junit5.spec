# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global junit5_home %{_datadir}/junit5
%global platform_version 1.14.5
%global kotlin_version 2.1.21

# Fetch build and runtime JARs through the Maven Central mirror used by OBS.
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           junit5
Version:        5.14.5
Release:        %autorelease
Summary:        JUnit 5 testing framework for Java
License:        EPL-2.0 AND Apache-2.0
URL:            https://junit.org/
VCS:            git:https://github.com/junit-team/junit-framework.git
#!RemoteAsset:  sha256:a05368e556e0041ac98c6022c37fc8a1bfce1a0bf7757a2c7393c110e4d465fa
Source0:        https://github.com/junit-team/junit-framework/archive/refs/tags/r%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        build-junit5.sh
Source2:        GenerateJreSources.java
#!RemoteAsset:  sha256:b509448ac506d607319f182537f0b35d71007582ec741832a1f111e5b5b70b38
Source3:        %{maven_central_mirror}/org/apiguardian/apiguardian-api/1.1.2/apiguardian-api-1.1.2.jar
#!RemoteAsset:  sha256:5b8a26205f6d5ea60ad9ce65ce4a40a2afe4c48abeec61bd0740a088c24e89f5
Source4:        %{maven_central_mirror}/org/assertj/assertj-core/3.27.3/assertj-core-3.27.3.jar
#!RemoteAsset:  sha256:fa08998aae1e7bdae83bde0712c50e8444d71c0e0c196bb2247ade8d4ad0eb90
Source5:        %{maven_central_mirror}/net/bytebuddy/byte-buddy/1.15.11/byte-buddy-1.15.11.jar
#!RemoteAsset:  sha256:90398b79d553650220f3b9aebe179ea8a65dfc577b655d92a4f0619b69bbc6de
Source6:        %{maven_central_mirror}/org/opentest4j/reporting/open-test-reporting-events/0.2.3/open-test-reporting-events-0.2.3.jar
#!RemoteAsset:  sha256:80e1d5727c1b7e80cdc0237126cee3ed79d4a775a2a5e77a9c61f2764931a6a8
Source7:        %{maven_central_mirror}/org/opentest4j/reporting/open-test-reporting-schema/0.2.3/open-test-reporting-schema-0.2.3.jar
#!RemoteAsset:  sha256:f0d54b46fb9e503b22abc65c45a48025aad16051903aaed11f6d974129f74252
Source8:        %{maven_central_mirror}/org/opentest4j/reporting/open-test-reporting-tooling-spi/0.2.3/open-test-reporting-tooling-spi-0.2.3.jar
#!RemoteAsset:  sha256:48e2df636cab6563ced64dcdff8abb2355627cb236ef0bf37598682ddf742f1b
Source9:        %{maven_central_mirror}/org/opentest4j/opentest4j/1.3.0/opentest4j-1.3.0.jar
#!RemoteAsset:  sha256:f86e30fffd10d2b13b8caa8d4b237a7ee61f2ffccf5b1941de718b765d235bf8
Source10:       %{maven_central_mirror}/info/picocli/picocli/4.7.7/picocli-4.7.7.jar
#!RemoteAsset:  sha256:667dfb1e812fa060443ae6efd53805daad0f8f6b1c449d20f0b0fce204b195a8
Source11:       %{maven_central_mirror}/com/sonofab1rd/univocity-parsers/2.10.1/univocity-parsers-2.10.1.jar
#!RemoteAsset:  sha256:38b39f60bb0e43e3a24ddd3cdbe598404e3a1137c1b1d7910012ae40bcb9b34a
Source12:       %{maven_central_mirror}/gg/jte/jte/3.2.1/jte-3.2.1.jar
#!RemoteAsset:  sha256:2511e17fa506618a67e836bfd014f2e7001f75b68fd84d2413183237889bfae7
Source13:       %{maven_central_mirror}/gg/jte/jte-extension-api/3.2.1/jte-extension-api-3.2.1.jar
#!RemoteAsset:  sha256:211674a5e6d03318d04413963e6fef0701afca69c94df24231e2306be93d144f
Source14:       %{maven_central_mirror}/gg/jte/jte-runtime/3.2.1/jte-runtime-3.2.1.jar
#!RemoteAsset:  sha256:1467931448a0817696ae2805b7b8b20bfb082652bf9c4efaed528930dc49389b
Source15:       %{maven_central_mirror}/org/yaml/snakeyaml/2.2/snakeyaml-2.2.jar
#!RemoteAsset:  sha256:1ba08a8b45da99339a0601134cc037b54cf85e9bc0edbe76dcbd27c2d684a977
Source16:       https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip

BuildArch:      noarch

# The RPM uses the original dependency JARs for its modules.
Patch2000:      2000-use-unshaded-module-dependencies.patch

BuildRequires:  bash
BuildRequires:  hamcrest
BuildRequires:  java-devel
BuildRequires:  junit
BuildRequires:  unzip

Provides:       bundled(apiguardian-api) = 1.1.2
Provides:       bundled(assertj-core) = 3.27.3
Provides:       bundled(byte-buddy) = 1.15.11
Provides:       bundled(open-test-reporting-events) = 0.2.3
Provides:       bundled(open-test-reporting-schema) = 0.2.3
Provides:       bundled(open-test-reporting-tooling-spi) = 0.2.3
Provides:       bundled(opentest4j) = 1.3.0
Provides:       bundled(picocli) = 4.7.7
Provides:       bundled(univocity-parsers) = 2.10.1

Requires:       hamcrest
Requires:       java-headless
Requires:       junit

%description
JUnit 5 provides the JUnit Platform for discovering and launching tests,
the Jupiter programming model and engine, and the Vintage engine for
running JUnit 4 tests. This package includes the platform console launcher,
suite support, and the engine test kit.

%prep
%autosetup -p1 -n junit-framework-r%{version}
mkdir -p build-rpm/lib build-rpm/build-deps
install -pm 0644 -t build-rpm/lib %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} \
    %{SOURCE7} %{SOURCE8} %{SOURCE9} %{SOURCE10} %{SOURCE11}
install -pm 0644 -t build-rpm/build-deps %{SOURCE12} %{SOURCE13} %{SOURCE14} %{SOURCE15}
unzip -q %{SOURCE16} -d build-rpm

%build
bash %{SOURCE1} %{version} %{platform_version} "$PWD/build-rpm/kotlinc" %{SOURCE2} \
    %{_datadir}/java/junit.jar %{_datadir}/java/hamcrest.jar

%install
install -d %{buildroot}%{_bindir} %{buildroot}%{_datadir}/java \
    %{buildroot}%{junit5_home}/modules %{buildroot}%{junit5_home}/lib
install -pm 0644 -t %{buildroot}%{junit5_home}/lib build-rpm/lib/*.jar
for archive in build-rpm/jars/*.jar; do
    filename=${archive##*/}
    module=${filename%%-[0-9]*}
    install -pm 0644 "$archive" %{buildroot}%{junit5_home}/modules/
    ln -sr %{buildroot}%{junit5_home}/modules/"$filename" %{buildroot}%{_datadir}/java/"$module.jar"
done
cat > %{buildroot}%{_bindir}/junit-platform-console <<'EOF'
#!/bin/sh
exec java -cp '%{junit5_home}/modules/*:%{junit5_home}/lib/*:%{_datadir}/java/junit.jar:%{_datadir}/java/hamcrest.jar' \
    org.junit.platform.console.ConsoleLauncher "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/junit-platform-console

%check
cat > build-rpm/PackageTest.java <<'EOF'
import org.junit.jupiter.api.condition.JRE;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

public class PackageTest {
    @ParameterizedTest
    @CsvSource({"20, 22", "40, 2"})
    void jupiter(int a, int b) {
        org.junit.jupiter.api.Assertions.assertEquals(42, a + b);
        org.junit.jupiter.api.Assertions.assertEquals(Runtime.version().feature(), JRE.currentVersionNumber());
    }

    @org.junit.Test
    public void vintage() {
        org.junit.Assert.assertEquals(42, 20 + 22);
    }
}
EOF
classpath="%{buildroot}%{junit5_home}/modules/*:%{buildroot}%{junit5_home}/lib/*:%{_datadir}/java/junit.jar:%{_datadir}/java/hamcrest.jar"
javac -cp "$classpath" -d build-rpm build-rpm/PackageTest.java
java -cp "$classpath" org.junit.platform.console.ConsoleLauncher execute \
    --class-path build-rpm --select-class PackageTest --fail-if-no-tests --reports-dir build-rpm/reports
grep -F 'tests="2"' build-rpm/reports/TEST-junit-jupiter.xml
grep -F 'tests="1"' build-rpm/reports/TEST-junit-vintage.xml
module_path="%{buildroot}%{junit5_home}/modules:%{buildroot}%{junit5_home}/lib:%{_datadir}/java/junit.jar:%{_datadir}/java/hamcrest.jar"
java --module-path "$module_path" \
    -m org.junit.platform.console/org.junit.platform.console.ConsoleLauncher engines

%files
%doc README.md
%license LICENSE.md NOTICE.md
%license junit-jupiter-params/LICENSE-univocity-parsers.md
%license junit-platform-console/LICENSE-picocli.md
%license junit-platform-reporting/LICENSE-open-test-reporting.md
%{_bindir}/junit-platform-console
%{_datadir}/java/junit-jupiter*.jar
%{_datadir}/java/junit-platform*.jar
%{_datadir}/java/junit-vintage-engine.jar
%{junit5_home}/

%changelog
%autochangelog
