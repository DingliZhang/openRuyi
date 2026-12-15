# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jline
Version:        3.30.6
Release:        %autorelease
Summary:        Terminal handling, line editing and completion for Java applications
License:        BSD-3-Clause AND Apache-2.0
URL:            https://github.com/jline/jline3
#!RemoteAsset:  sha256:6f516c6902324a21f9ee2db4b6472c71627cf44060a433c8ff4ec757427a5ece
Source0:        https://codeload.github.com/jline/jline3/tar.gz/refs/tags/jline-%{version}#/jline3-jline-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dnobundle
BuildOption(build):  -Dlibrary.jline.path=$PWD

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.albfernandez:juniversalchardet)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.jimfs:jimfs)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.easymock:easymock)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  nano
Recommends:     mvn(com.github.albfernandez:juniversalchardet)

%description
JLine provides Java libraries for reading and editing command lines,
terminal I/O, syntax highlighting and interactive consoles.

%package terminal-ffm
Summary:        JLine terminal provider for the Java 22 foreign function and memory API

%description terminal-ffm
This terminal provider accesses the native platform with the foreign
function and memory API available since Java 22.

%prep
%autosetup -n jline3-jline-%{version}
# Njord stages releases in remote repositories.
rm .mvn/extensions.xml
cp -p console-ui/LICENSE.txt LICENSE-APACHE.txt
# The system library path supplies the JNI library on the target architecture.
rm -r native/src/main/resources/org/jline/nativ/*/
find . -name '*.jar' -delete
%pom_change_dep -r com.googlecode.juniversalchardet:juniversalchardet com.github.albfernandez:juniversalchardet
# Use the GraalVM configuration files shipped in native/src/main/resources.
%pom_remove_plugin :exec-maven-plugin native
%pom_remove_dep :picocli-codegen native
# The distribution Jansi uses the Java fallback and lacks CLibrary.isatty.
# Build the native JLine, JNA and FFM terminal providers.
%pom_disable_module terminal-jansi
%pom_disable_module groovy
%pom_disable_module remote-ssh
%pom_disable_module remote-telnet
%pom_disable_module curses
%pom_disable_module demo
%pom_disable_module graal
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :native-image-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin terminal-ffm
sed -i '/<arg>-Werror<\/arg>/d' pom.xml

# Only the FFM provider needs Java 22. Keep the other modules usable on Java 8.
%mvn_package :jline-terminal-ffm terminal-ffm

%build -p
%{__cc} %{build_cflags} -fPIC -fvisibility=hidden -shared \
    -Inative/src/main/native -I%{java_home}/include -I%{java_home}/include/linux \
    native/src/main/native/{jlinenative,clibrary}.c %{build_ldflags} -o libjlinenative.so

%install -a
install -Dpm 0755 libjlinenative.so %{buildroot}%{_libdir}/libjlinenative.so

%files -f .mfiles
%doc README.md
%license LICENSE.txt LICENSE-APACHE.txt
%{_libdir}/libjlinenative.so

%files terminal-ffm -f .mfiles-terminal-ffm
%license LICENSE.txt

%changelog
%autochangelog
