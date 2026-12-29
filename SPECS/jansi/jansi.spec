# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1

Name:           jansi
Version:        2.4.3
Release:        %autorelease
Summary:        ANSI terminal output for Java applications
License:        Apache-2.0
URL:            https://fusesource.github.io/jansi/
VCS:            git:https://github.com/fusesource/jansi.git
#!RemoteAsset:  sha256:2a1f5db720a179c7d6c447d1aa871633f0d63158d19ee3b396eadd600952e588
Source0:        https://codeload.github.com/fusesource/jansi/tar.gz/refs/tags/jansi-%{version}#/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  java-devel
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.fusesource:fusesource-pom:pom:)
%endif

# JansiLoader loads this library for the Java terminal API.
%global __provides_exclude_from ^%{_libdir}/libjansi[.]so$

%description
ANSI terminal output for Java applications.

%prep
%autosetup -n jansi-jansi-%{version}
# Load the locally built JNI library from java.library.path.
rm -r src/main/resources/org/fusesource/jansi/internal/native

%pom_xpath_remove "pom:build/pom:extensions"
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :moditect-maven-plugin
%pom_remove_plugin :exec-maven-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin

%build
%mvn_build -j -f
# Use the JDK module compiler for the upstream Moditect descriptor.
cat > module-info.java <<'EOF'
module org.fusesource.jansi {
    exports org.fusesource.jansi;
    exports org.fusesource.jansi.io;
}
EOF
javac --release 9 --patch-module org.fusesource.jansi=target/classes -d modules module-info.java
jar --update --file target/jansi-%{version}.jar --release 9 -C modules module-info.class
%{__cc} %{optflags} -I%{java_home}/include -I%{java_home}/include/linux -fPIC -shared \
    %{build_ldflags} -Wl,-soname,libjansi.so -o libjansi.so src/main/native/*.c

%install
%mvn_install
install -Dpm 0755 libjansi.so %{buildroot}%{_libdir}/libjansi.so

%files -f .mfiles
%doc readme.md
%license license.txt
%{_libdir}/libjansi.so

%changelog
%autochangelog
