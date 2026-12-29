# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jline
Version:        4.7.1
Release:        %autorelease
Summary:        Terminal handling, line editing and completion for Java applications
License:        BSD-3-Clause AND Apache-2.0
URL:            https://github.com/jline/jline3
#!RemoteAsset:  sha256:24f57e718e19d3fe28c1e6c57ad2e8f2243a6157e955f9e23cc4435abaaba8b0
Source0:        https://codeload.github.com/jline/jline3/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dnobundle

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.albfernandez:juniversalchardet)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
Recommends:     mvn(com.github.albfernandez:juniversalchardet)

# JLineNativeLoader loads the JNI terminal backend.
%global __provides_exclude_from ^%{_libdir}/libjlinenative[.]so$

%description
JLine provides Java libraries for reading and editing command lines,
terminal I/O, syntax highlighting and interactive consoles.

%package terminal-ffm
Summary:        JLine terminal provider for the Java 22 foreign function and memory API

%description terminal-ffm
This terminal provider accesses the native platform with the foreign
function and memory API available since Java 22.

%prep
%autosetup -n jline3-%{version}
# Nisse normally reads the revision and timestamp from the Git checkout.
rm .mvn/extensions.xml .mvn/maven.config
sed -i -e 's/${nisse.jgit.dynamicVersion}/%{version}/g' -e '/<project.build.outputTimestamp>/d' pom.xml */pom.xml
cp -p console-ui/LICENSE.txt LICENSE-APACHE.txt
# The system library path supplies the JNI library on the target architecture.
rm -r native/src/main/resources/org/jline/nativ/*/
find . -name '*.jar' -delete
%pom_change_dep -r com.googlecode.juniversalchardet:juniversalchardet com.github.albfernandez:juniversalchardet
sed -i 's/requires static juniversalchardet;/requires static com.github.albfernandez.juniversalchardet;/' builtins/src/main/java/module-info.java
# Use the GraalVM configuration files shipped in native/src/main/resources.
%pom_remove_plugin :exec-maven-plugin native
%pom_remove_dep :picocli-codegen native
%pom_disable_module picocli
%pom_disable_module groovy
%pom_disable_module remote-ssh
%pom_disable_module remote-telnet
%pom_disable_module demo
%pom_disable_module graal
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :native-image-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin terminal-ffm console-provider
%pom_remove_plugin :maven-dependency-plugin console-ui
sed -i '/<arg>-Werror<\/arg>/d' pom.xml console-provider/pom.xml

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
