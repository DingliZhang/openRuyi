# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global guava_version         33.4.8
%global failureaccess_version 1.0.3

Name:           guava33
Version:        %{guava_version}
Release:        %autorelease
Summary:        Google core Java libraries, version 33
License:        Apache-2.0
URL:            https://github.com/google/guava
VCS:            git:https://github.com/google/guava.git
#!RemoteAsset:  sha256:9f0e1452af74b3d48c9b08b1ad963e7340dc40c12de6655ead17c031719329c7
Source0:        https://github.com/google/guava/archive/refs/tags/v%{guava_version}.tar.gz#/guava-%{guava_version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(org.jspecify:jspecify)

Requires:       %{name}-failureaccess = %{failureaccess_version}-%{release}

%description
Guava provides immutable collections, caching, concurrency utilities,
graphs, hashing, and input/output utilities. This package supplies the
33.x Java release series for applications that use those APIs.

%package        failureaccess
Version:        %{failureaccess_version}
Summary:        Internal future failure access for Guava 33

%description    failureaccess
The support classes for accessing failures in Guava's future
implementations.

%prep
%autosetup -n guava-%{guava_version}

%pom_remove_parent futures/failureaccess
%pom_xpath_inject pom:project '<groupId>com.google.guava</groupId>' futures/failureaccess
%pom_xpath_remove 'pom:project/pom:build' futures/failureaccess

%pom_remove_parent guava
%pom_xpath_inject pom:project '<groupId>com.google.guava</groupId><version>%{guava_version}-jre</version>' guava
%pom_xpath_remove 'pom:project/pom:build|pom:project/pom:profiles' guava
# Guava supplies ListenableFuture. The upstream placeholder JAR is empty.
%pom_remove_dep :listenablefuture guava
%pom_change_dep :jspecify org.jspecify:jspecify:1.0.0 guava
%pom_change_dep :error_prone_annotations com.google.errorprone:error_prone_annotations:2.36.0 guava
%pom_change_dep :j2objc-annotations com.google.j2objc:j2objc-annotations:3.0.0 guava

%build
failureaccess=futures/failureaccess
annotations="$(xmvn-resolve com.google.errorprone:error_prone_annotations):$(xmvn-resolve com.google.j2objc:j2objc-annotations):$(xmvn-resolve org.jspecify:jspecify)"

install -d "$failureaccess/target/classes/META-INF" "$failureaccess/target/java9"
find "$failureaccess/src" -type f -name '*.java' ! -name module-info.java -print | \
    LC_ALL=C sort > "$failureaccess/target/sources"
javac --release 8 -encoding UTF-8 -d "$failureaccess/target/classes" @"$failureaccess/target/sources"
javac --release 9 --patch-module "com.google.common.util.concurrent.internal=$failureaccess/target/classes" \
    -d "$failureaccess/target/java9" "$failureaccess/src/module-info.java"
install -pm 0644 LICENSE "$failureaccess/target/classes/META-INF/"
jar --create --file "$failureaccess/target/failureaccess.jar" -C "$failureaccess/target/classes" . \
    --release 9 -C "$failureaccess/target/java9" .

compile_path="$annotations:$failureaccess/target/failureaccess.jar"
install -d guava/target/classes/META-INF guava/target/java9
find guava/src -type f -name '*.java' ! -name module-info.java -print | \
    LC_ALL=C sort > guava/target/sources
# Match the upstream compiler flags for access to sun.misc.Unsafe.
javac -source 8 -target 8 -XDignore.symbol.file -encoding UTF-8 -cp "$compile_path" \
    -d guava/target/classes @guava/target/sources
javac --release 9 --module-path "$compile_path" --patch-module com.google.common=guava/target/classes \
    -d guava/target/java9 guava/src/module-info.java
install -pm 0644 LICENSE guava/target/classes/META-INF/
jar --create --file guava/target/guava.jar -C guava/target/classes . --release 9 -C guava/target/java9 .

%mvn_compat_version com.google.guava:guava %{guava_version}-jre
%mvn_compat_version com.google.guava:failureaccess %{failureaccess_version}
%mvn_package :failureaccess failureaccess
%mvn_artifact "$failureaccess/pom.xml" "$failureaccess/target/failureaccess.jar"
%mvn_artifact guava/pom.xml guava/target/guava.jar

%install
%mvn_install

%check
cat > CollectionSmoke.java <<'JAVA'
import com.google.common.collect.ImmutableList;
import com.google.common.util.concurrent.SettableFuture;

class CollectionSmoke {
    public static void main(String[] args) throws Exception {
        var future = SettableFuture.<String>create();
        future.set("openRuyi");
        if (!ImmutableList.of(future.get()).contains("openRuyi")) {
            throw new AssertionError();
        }
    }
}
JAVA
java -cp guava/target/guava.jar:futures/failureaccess/target/failureaccess.jar CollectionSmoke.java

%files -f .mfiles
%doc README.md
%license LICENSE

%files failureaccess -f .mfiles-failureaccess
%license LICENSE

%changelog
%autochangelog
