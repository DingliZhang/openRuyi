# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The ELF libraries are resources of the two platform classifier JARs.
%global debug_package %{nil}

Name:           netty-tcnative
Version:        2.0.74.Final
Release:        %autorelease
Summary:        Native TLS transport for Netty using the system OpenSSL
License:        Apache-2.0
URL:            https://netty.io/wiki/forked-tomcat-native.html
VCS:            git:https://github.com/netty/netty-tcnative.git
#!RemoteAsset:  sha256:ea8170e22fa2685f3fd75dd1354e490541b38dac29b34b7afbf56cdcc393d447
Source0:        https://codeload.github.com/netty/netty-tcnative/tar.gz/refs/tags/netty-tcnative-parent-%{version}#/netty-tcnative-netty-tcnative-parent-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  apr-devel
BuildRequires:  boringssl
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  netty-jni-util
BuildRequires:  openssl-devel
BuildRequires:  pkg-config
Requires:       apr%{?_isa}
Requires:       openssl%{?_isa}

%description
Netty's JNI bindings to the Apache Portable Runtime and OpenSSL.
The Linux classifier provides the native library for the host architecture.

%package classes
Summary:        Java classes for Netty native TLS transports
BuildArch:      noarch

%description classes
Shared API and Java code for the native OpenSSL and BoringSSL transports.

%package boringssl-static
Summary:        Netty TLS transport statically linked to BoringSSL
Requires:       apr%{?_isa}
Requires:       libstdc++%{?_isa}

%description boringssl-static
The BoringSSL implementation of the native TLS transport for Netty.
It uses the same Java API as the system OpenSSL implementation.

%prep
%autosetup -n netty-tcnative-netty-tcnative-parent-%{version}
cp -p %{_licensedir}/boringssl/LICENSE LICENSE.boringssl
cp -p %{_licensedir}/netty-jni-util/NOTICE.txt NOTICE.jni-util

# Upstream profiles download and build APR, JNI helpers and TLS libraries.
# Use both distribution TLS implementations in a single offline reactor.
%pom_remove_dep :netty-jni-util
%pom_remove_dep :netty-build-common
%pom_xpath_remove pom:project/pom:profiles
%pom_xpath_remove pom:project/pom:build . openssl-classes openssl-dynamic boringssl-static
%pom_xpath_remove pom:project/pom:profiles openssl-dynamic boringssl-static
%pom_xpath_inject pom:project '
  <modules>
    <module>openssl-classes</module>
    <module>openssl-dynamic</module>
    <module>boringssl-static</module>
  </modules>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin openssl-classes '
  <executions><execution><phase>process-classes</phase>
    <goals><goal>manifest</goal></goals>
  </execution></executions>
  <configuration><instructions>
    <Automatic-Module-Name>${javaModuleName}</Automatic-Module-Name>
    <Export-Package>io.netty.internal.tcnative</Export-Package>
  </instructions></configuration>'
%pom_add_plugin :maven-jar-plugin openssl-classes '
  <configuration><archive>
    <manifestFile>target/classes/META-INF/MANIFEST.MF</manifestFile>
  </archive></configuration>'

# The base artifacts are portable. Only the classifier carries native code.
for module in openssl-dynamic boringssl-static; do
    %pom_add_plugin :maven-jar-plugin "$module" '
      <executions><execution>
        <id>native-jar</id>
        <goals><goal>jar</goal></goals>
        <configuration>
          <classifier>linux-%{_target_cpu}</classifier>
          <classesDirectory>${project.build.directory}/native</classesDirectory>
          <archive><manifestEntries>
            <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
            <Bundle-SymbolicName>io.netty.${project.artifactId}.linux.%{_target_cpu}</Bundle-SymbolicName>
            <Bundle-Version>${project.version}</Bundle-Version>
            <Fragment-Host>io.netty.tcnative-classes</Fragment-Host>
            <Bundle-NativeCode>META-INF/native/libnetty_tcnative_linux_%{_target_cpu}.so;osname=linux;processor=%{_target_cpu}</Bundle-NativeCode>
            <Automatic-Module-Name>${javaModuleNameNative}</Automatic-Module-Name>
          </manifestEntries></archive>
        </configuration>
      </execution></executions>'
done
%pom_xpath_inject pom:properties '
    <os.detected.name>linux</os.detected.name>
    <os.detected.arch>%{_target_cpu}</os.detected.arch>'

%mvn_package :netty-tcnative:jar:linux-%{_target_cpu}: __default
%mvn_package :netty-tcnative-parent netty-tcnative-classes
%mvn_package :netty-tcnative-classes netty-tcnative-classes
%mvn_package :netty-tcnative-boringssl-static netty-tcnative-boringssl-static

%build -p
for module in openssl-dynamic boringssl-static; do
    if [ "$module" = openssl-dynamic ]; then
        includes="$(pkg-config --cflags openssl)"
        libs="$(pkg-config --libs openssl)"
    else
        includes="-I%{_includedir}/boringssl"
        libs="-L%{_libdir}/boringssl -lssl -lcrypto"
    fi

    mkdir -p "$module/target/native/META-INF/native" \
        "$module/target/test-classes/META-INF/native/linux-%{_target_cpu}"
    pushd "$module/target"
    %{__cc} %{build_cflags} -std=gnu11 -fPIC $includes \
        -I%{java_home}/include -I%{java_home}/include/linux \
        $(pkg-config --cflags apr-1) -I../../openssl-dynamic/src/main/c \
        -c ../../openssl-dynamic/src/main/c/*.c
    library=native/META-INF/native/libnetty_tcnative_linux_%{_target_cpu}.so
    %{__cxx} %{build_ldflags} -shared -Wl,-z,defs,-S,--exclude-libs,ALL \
        -o "$library" *.o -lnetty_jni_util $libs $(pkg-config --libs apr-1) -lpthread -ldl
    # The upstream JNI tests load the unqualified filename from the platform directory.
    cp -p "$library" test-classes/META-INF/native/linux-%{_target_cpu}/libnetty_tcnative.so
    popd
done

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt NOTICE.jni-util

%files classes -f .mfiles-netty-tcnative-classes
%license LICENSE.txt NOTICE.txt

%files boringssl-static -f .mfiles-netty-tcnative-boringssl-static
%license LICENSE.txt NOTICE.txt NOTICE.jni-util LICENSE.boringssl

%changelog
%autochangelog
