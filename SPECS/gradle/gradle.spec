# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global gradle_home %{_libexecdir}/gradle
%global native_platform_version 0.22-milestone-30
%global file_events_version 0.2.8

# The native ELF objects are stored inside JARs.
%global debug_package %{nil}

Name:           gradle
Version:        9.9.3
Release:        %autorelease
Summary:        Build automation tool for the Java Virtual Machine
License:        Apache-2.0 AND BSD-3-Clause AND EPL-2.0 AND LGPL-2.1-or-later AND MIT
URL:            https://gradle.org/
VCS:            git:https://github.com/gradle/gradle.git

# Use the verified JVM release and build the Linux native integrations from source.
#!RemoteAsset:  sha256:4f2135b741f272acc88c168a52202a0a63fceee0cd61ee753da79694cd2b1e4b
Source0:        https://downloads.gradle.org/distributions/gradle-%{version}-bin.zip
#!RemoteAsset:  sha256:2e8bc32beaac8bbe80ff335df947ba236777942b02cb899dbf78c3ab51f2554a
Source1:        https://github.com/gradle/native-platform/archive/refs/tags/%{native_platform_version}.tar.gz#/native-platform-%{native_platform_version}.tar.gz
#!RemoteAsset:  sha256:f7872a43306c987778963ecc37b04262f384292a3abceea25cf6e03ba28da31a
Source2:        https://github.com/gradle/gradle-fileevents/archive/refs/tags/%{file_events_version}.tar.gz#/gradle-fileevents-%{file_events_version}.tar.gz
Source3:        build-gradle-native.sh
Source4:        GradleNativeSmoke.java

ExclusiveArch:  aarch64 riscv64 x86_64

# Select the RISC-V JNI file watcher built below.
Patch2000:      2000-add-riscv64-file-events.patch

# Give the inotify buffer valid elements before handling events.
Patch2001:      2001-initialize-linux-file-events-buffer.patch

BuildRequires:  bash
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  unzip

Provides:       bundled(gradle-fileevents) = %{file_events_version}
Provides:       bundled(native-platform) = 0.22~milestone30

Requires:       coreutils
Requires:       findutils
Requires:       java-devel
Requires:       libstdc++
Requires:       ncurses
Requires:       sed

%description
Gradle builds, tests, and publishes JVM projects. It supports Groovy and
Kotlin build scripts, dependency management, incremental builds, and
Linux file system watching.

%prep
%autosetup -N
tar -xf %{SOURCE1}
tar -xf %{SOURCE2}
%autopatch -p1

%build
%set_build_flags
bash %{SOURCE3} "$PWD" native-platform-%{native_platform_version} \
    gradle-fileevents-%{file_events_version} %{native_platform_version} %{file_events_version} %{_arch}

%install
install -Dpm 0755 bin/gradle %{buildroot}%{gradle_home}/bin/gradle
cp -pr lib init.d %{buildroot}%{gradle_home}/
install -d %{buildroot}%{_bindir}
ln -sr %{buildroot}%{gradle_home}/bin/gradle %{buildroot}%{_bindir}/gradle

%check
mkdir -p build-rpm/smoke/src/main/java build-rpm/smoke-native
java --enable-native-access=ALL-UNNAMED -cp '%{buildroot}%{gradle_home}/lib/*' \
    %{SOURCE4} "$PWD/build-rpm/smoke-native"

echo "rootProject.name = 'gradle-smoke'" > build-rpm/smoke/settings.gradle
echo "plugins { id 'java' }" > build-rpm/smoke/build.gradle
cat > build-rpm/smoke/src/main/java/Hello.java <<'EOF'
public class Hello {
    public static void main(String[] args) {
        System.out.println("Gradle built Hello");
    }
}
EOF
export GRADLE_USER_HOME="$PWD/build-rpm/gradle-home"
%{buildroot}%{_bindir}/gradle --offline --no-daemon --console=plain --max-workers=2 \
    -p build-rpm/smoke build
java -cp build-rpm/smoke/build/libs/gradle-smoke.jar Hello | grep -Fx 'Gradle built Hello'

%files
%doc README
%license LICENSE NOTICE
%{_bindir}/gradle
%{gradle_home}/

%changelog
%autochangelog
