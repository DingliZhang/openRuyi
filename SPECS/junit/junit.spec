# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit
Version:        4.13.2
Release:        %autorelease
Summary:        Unit testing framework for Java
License:        EPL-1.0
URL:            https://github.com/junit-team/junit4
VCS:            git:https://github.com/junit-team/junit4.git
#!RemoteAsset:  sha256:1b6d700fc374c82951d247f6d80238951d87c61661ceb151f9fbf40f65413561
Source0:        %{url}/archive/refs/tags/r%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-bootstrap
BuildRequires:  mvn(org.hamcrest:hamcrest)

Requires:       hamcrest
Requires:       java-headless

%patchlist
# Upstream compatibility with JDKs that disable the SecurityManager.
# https://github.com/junit-team/junit4/commit/6ba9c4dc1e71e9ceb2e35991e8fc0e4aee69ad6e
1000-Remove-SecurityManager-from-command-line-tests.patch

# Debian compatibility fix for Hamcrest.
# https://sources.debian.org/patches/junit4/4.13.2-6/
2000-hamcrest-compatibility.patch

# Debian compatibility fix for the ThreadGroup API.
# https://sources.debian.org/patches/junit4/4.13.2-6/
2001-java21-compatibility.patch

# Hamcrest 2.1 removed its build-time Factory annotation.
# https://github.com/hamcrest/JavaHamcrest/blob/v3.0/CHANGES.md
2002-remove-obsolete-hamcrest-factory-annotations.patch

%description
JUnit 4 is a framework for writing and running unit tests in Java.
It provides assertions, test annotations, test runners, and support
for suites and parameterized tests.

%prep
%autosetup -n junit4-r%{version} -p1
sed 's/@version@/%{version}/g' src/main/java/junit/runner/Version.java.template \
    > src/main/java/junit/runner/Version.java

%build
mkdir -p build-rpm/classes
hamcrest_jar=$(%{jpb_env} xmvn-resolve org.hamcrest:hamcrest)
# Verify that XMvn selected the installed Hamcrest RPM.
test "$(rpm -qf --qf '%%{NAME}' "$hamcrest_jar")" = hamcrest
rpm -qf "$hamcrest_jar"
printf '%s\n' "$hamcrest_jar" > build-rpm/hamcrest-jar
find src/main/java -name '*.java' | LC_ALL=C sort > build-rpm/main.sources
javac --release 17 -encoding ISO-8859-1 -proc:none -cp "$hamcrest_jar" \
    -d build-rpm/classes @build-rpm/main.sources
cp -pr src/main/resources/. build-rpm/classes/
cat > build-rpm/manifest.mf <<'EOF'
Automatic-Module-Name: junit
Implementation-Title: JUnit
Implementation-Version: %{version}
EOF
jar --create --file build-rpm/junit.jar --manifest build-rpm/manifest.mf \
    -C build-rpm/classes . LICENSE-junit.txt

%install
install -Dpm 0644 build-rpm/junit.jar %{buildroot}%{_datadir}/java/junit-%{version}.jar
ln -s junit-%{version}.jar %{buildroot}%{_datadir}/java/junit.jar

%check
mkdir -p build-rpm/tests
find src/test/java -name '*.java' | LC_ALL=C sort > build-rpm/test.sources
test_cp="$(cat build-rpm/hamcrest-jar):build-rpm/junit.jar:build-rpm/tests"
# Keep the pre-nestmate class shape used by the serialized test fixtures.
javac --release 8 -encoding ISO-8859-1 -proc:none -cp "$test_cp" \
    -d build-rpm/tests @build-rpm/test.sources
cp -pr src/test/resources/. build-rpm/tests/
java -cp "$test_cp" org.junit.runner.JUnitCore org.junit.tests.AllTests

%files
%doc README.md
%license LICENSE-junit.txt NOTICE.txt
%{_datadir}/java/junit-%{version}.jar
%{_datadir}/java/junit.jar

%changelog
%autochangelog
