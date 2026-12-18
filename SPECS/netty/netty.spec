# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# All JNI objects are packaged as resources inside their classifier JARs.
%global debug_package %{nil}
%global brotli_version 1.16.0

Name:           netty
Version:        4.2.22.Final
Release:        %autorelease
Summary:        Asynchronous network application framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT
URL:            https://netty.io/
VCS:            git:https://github.com/netty/netty.git
#!RemoteAsset:  sha256:5501f30cda0e4e648f0b96389fad2bca855f68f2dc659ed7f03acfa5927540b0
Source0:        https://codeload.github.com/netty/netty/tar.gz/refs/tags/netty-%{version}#/netty-%{version}.tar.gz
#!RemoteAsset:  sha256:7805070f55dabf008215352a1479aed7ea2b944288858c2bdee4f16e9ea4974d
Source1:        https://codeload.github.com/hyperxpro/Brotli4j/tar.gz/refs/tags/v%{brotli_version}#/Brotli4j-v%{brotli_version}.tar.gz
ExclusiveArch:  x86_64 riscv64
BuildSystem:    maven

# https://github.com/hyperxpro/Brotli4j/pull/145
Patch1000:      1000-brotli4j-expose-encoder-operation.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Plinux-native-dependencies
BuildOption(build):  -DskipITs=true

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  brotli-devel
BuildRequires:  gcc-c++
BuildRequires:  pkg-config
BuildRequires:  java-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(ant-contrib:ant-contrib)
BuildRequires:  mvn(com.barchart.udt:barchart-udt-bundle)
BuildRequires:  mvn(com.fasterxml:aalto-xml)
BuildRequires:  mvn(com.github.jponge:lzma-java)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.protobuf.nano:protobuf-javanano)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.jcraft:jzlib)
BuildRequires:  mvn(com.ning:compress-lzf)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.github.dmlloyd.module-info:module-info)
BuildRequires:  mvn(io.netty:netty-tcnative-classes)
BuildRequires:  mvn(io.netty:netty-tcnative::linux-%{_target_cpu}:)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(kr.motd.maven:os-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.basepom.maven:duplicate-finder-maven-plugin)
BuildRequires:  mvn(org.bouncycastle:bc-jdk18on-bom:pom:)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bctls-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.fusesource.hawtjni:hawtjni-maven-plugin)
BuildRequires:  mvn(org.graalvm.sdk:nativeimage)
BuildRequires:  mvn(org.jboss.marshalling:jboss-marshalling)
BuildRequires:  mvn(org.jboss:jdk-misc)
BuildRequires:  mvn(org.jctools:jctools-core)
BuildRequires:  mvn(org.jctools:jctools-core-jdk11)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.lz4:lz4-java)
BuildRequires:  mvn(org.rxtx:rxtx)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  netty-jni-util

%description
Netty provides asynchronous transports, buffers and protocol implementations
for network applications. This package includes the Linux epoll
and io_uring classifiers for the host architecture alongside the Java modules.

%global netty_version %{version}

%package -n brotli4j
Version:        %{brotli_version}
Summary:        Java bindings for the Brotli compression library
Requires:       brotli%{?_isa}
Requires:       libstdc++%{?_isa}

%description -n brotli4j
Brotli4j provides Java compression and decompression streams and the
corresponding Linux JNI implementation backed by the system Brotli library.

%prep
%autosetup -p1 -n netty-netty-%{netty_version} -a 1

# The Unix transport archive is linked into both epoll and io_uring.
# Start it with the packaged JNI objects and ship the matching public header.
%pom_remove_dep :netty-jni-util transport-native-unix-common
%pom_remove_plugin :maven-dependency-plugin transport-native-unix-common
sed -i '/$(AR) rcs/i\	cp %{_libdir}/libnetty_jni_util.a $@' transport-native-unix-common/Makefile
install -Dpm 0644 %{_includedir}/netty_jni_util.h \
    transport-native-unix-common/target/netty-jni-util/netty_jni_util.h
cp -p %{_licensedir}/netty-jni-util/NOTICE.txt NOTICE.jni-util

# The distribution OpenJDK provider loads its JNI library from the system.
%pom_xpath_set pom:properties/pom:conscrypt.artifactId conscrypt-openjdk
rm -f .mvn/wrapper/maven-wrapper.jar

# Publication and network-dependent API comparison do not run in RPM builds.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :revapi-maven-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :xml-maven-plugin
%pom_remove_plugin :forbiddenapis
# dev-tools only bundles signatures.txt for the forbidden APIs check.
%pom_disable_module dev-tools
%pom_remove_dep :netty-dev-tools common
%pom_remove_plugin :maven-remote-resources-plugin

# Upstream e8c652238cd8 removed the last Caliper benchmarks from UDT.
%pom_remove_dep com.google.caliper:caliper . transport-udt

# Preserve Java APIs and compile the Linux native transports locally.
%pom_disable_module resolver-dns-native-macos
%pom_disable_module transport-native-kqueue
%pom_xpath_set pom:properties/pom:tcnative.classifier linux-%{_target_cpu}

for pom in all codec-http3; do
    %pom_xpath_remove "//pom:dependency[pom:classifier and starts-with(pom:classifier, 'linux-') and pom:classifier!='linux-%{_target_cpu}']" "$pom"
    %pom_xpath_remove "//pom:dependency[pom:classifier and (starts-with(pom:classifier, 'osx-') or starts-with(pom:classifier, 'windows-'))]" "$pom"
done

# Drop only unsupported deployment profiles from the packaged aggregate POM.
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='mac' or pom:id='native-dependencies']" all
%pom_xpath_remove "//pom:dependency[pom:groupId='com.aayushatharva.brotli4j' and starts-with(pom:artifactId, 'native-') and pom:artifactId!='native-linux-%{_target_cpu}']" codec-compression

# Restore native QUIC after packaging the pinned BoringSSL and quiche sources
# and their offline Rust dependencies. Keep the HTTP/3 and QUIC Java APIs.
%pom_disable_module codec-native-quic
%pom_remove_dep :netty-codec-native-quic all codec-http3
%pom_remove_plugin :netty-incubator-h3spec-maven-plugin codec-http3

# Exclude the test harnesses, examples and benchmarks from the reactor.
for module in testsuite testsuite-common transport-native-unix-common-tests \
    testsuite-autobahn testsuite-http2 testsuite-jpms testsuite-karaf \
    testsuite-osgi testsuite-shading testsuite-native testsuite-native-image \
    testsuite-native-image-client testsuite-native-image-client-runtime-init \
    transport-blockhound-tests microbench example; do
    %pom_disable_module "$module"
done

# Brotli4j uses netty-buffer, and netty-codec-compression uses Brotli4j.
# Build these modules in a single reactor so Maven orders both edges.
mv Brotli4j-%{brotli_version} brotli
%pom_xpath_inject pom:project/pom:modules '<module>brotli</module>'
%pom_disable_module all brotli
%pom_xpath_remove pom:project/pom:profiles brotli/natives brotli/brotli4j brotli/natives/linux-%{_target_cpu}
%pom_xpath_remove "//pom:modules/pom:module[.!='linux-%{_target_cpu}']" brotli/natives
%pom_add_dep com.aayushatharva.brotli4j:native-linux-%{_target_cpu}:%{brotli_version} brotli/brotli4j
%pom_remove_dep io.netty:netty-buffer brotli
%pom_add_dep io.netty:netty-buffer:%{netty_version} brotli/brotli4j '<optional>true</optional>'
%pom_remove_plugin :nexus-staging-maven-plugin brotli
%pom_remove_plugin :maven-gpg-plugin brotli
%pom_remove_plugin :maven-source-plugin brotli
%pom_remove_plugin :maven-javadoc-plugin brotli

# Use the same JPMS descriptor generator as Netty.
native=brotli/natives/linux-%{_target_cpu}
for module in brotli/brotli4j brotli/service "$native"; do
    %pom_remove_plugin :moditect-maven-plugin "$module"
    %pom_add_plugin io.github.dmlloyd.module-info:module-info "$module" '
        <executions><execution>
          <phase>process-classes</phase><goals><goal>generate</goal></goals>
          <configuration>
            <moduleName>${javaModuleName}</moduleName>
            <outputDirectory>${project.build.outputDirectory}/META-INF/versions/9</outputDirectory>
          </configuration>
        </execution></executions>'
done
cat > brotli/service/module-info.yml <<'YAML'
exports:
  - package: com.aayushatharva.brotli4j.service
YAML
cat > brotli/brotli4j/module-info.yml <<'YAML'
requires:
  - module: com.aayushatharva.brotli4j.service
  - module: io.netty.buffer
    static: true
exports:
  - package: com.aayushatharva.brotli4j
  - package: com.aayushatharva.brotli4j.common
  - package: com.aayushatharva.brotli4j.decoder
  - package: com.aayushatharva.brotli4j.encoder
uses:
  - com.aayushatharva.brotli4j.service.BrotliNativeProvider
YAML
cat > "$native/module-info.yml" <<'YAML'
requires:
  - module: com.aayushatharva.brotli4j.service
exports:
  - package: com.aayushatharva.brotli4j.linux.%{_target_cpu}
    to:
      - com.aayushatharva.brotli4j
provides:
  - serviceType: com.aayushatharva.brotli4j.service.BrotliNativeProvider
    with:
      - com.aayushatharva.brotli4j.linux.%{_target_cpu}.NativeLoader
YAML
%mvn_package 'com.aayushatharva.brotli4j:*' brotli4j

# The source archive carries the revision in its PAX header. Keep Netty's
# version metadata without invoking git in every module.
rev=047be555991da782e37ede6bfcbad5d61ceec294
commit_date=$(date -u -r LICENSE.txt '+%%Y-%%m-%%d %%H:%%M:%%S +0000')
%pom_xpath_replace "pom:exec[@outputproperty='gitOutput.lastCommit']" \
    "<property name='gitOutput.lastCommit' value='${rev:0:8} $rev $commit_date'/>"
%pom_xpath_remove "pom:exec[@outputproperty='gitOutput.repoStatus']"
%pom_remove_plugin :maven-source-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"

# The substitution annotations ship in the GraalVM SDK.
%pom_change_dep org.graalvm.nativeimage:svm org.graalvm.sdk:nativeimage . common buffer

# Apply the production templates from common/src/main/script/codegen.groovy.
%pom_remove_plugin :groovy-maven-plugin common
src=common/src/main/templates/io/netty/util/collection
out=common/target/generated-sources/collections/java/io/netty/util/collection
mkdir -p "$out"
for key in byte char short int long; do
    name=${key^}
    object=$name
    hash='(int) key'
    case $key in
        char) object=Character ;;
        int)  object=Integer ;;
        long) hash='(int) (key ^ (key >>> 32))' ;;
    esac
    for input in "$src"/K*.template; do
        suffix=${input##*/K}
        sed -e "s/@K@/$name/g" -e "s/@k@/$key/g" -e "s/@O@/$object/g" \
            -e "s/@KEY_NUMBER_METHOD@/${key}Value/g" -e "s/@HASH_CODE@/$hash/g" \
            "$input" > "$out/$name${suffix%.template}.java"
    done
done

# These stubs are used only when compiling for the Java 8 API.
%mvn_package :netty-ffm-stub __noinstall
%mvn_package :netty-jfr-stub __noinstall
%mvn_package :netty-varhandle-stub __noinstall

# XMvn otherwise drops the attached Linux artifacts at installation.
%mvn_package :netty-transport-native-unix-common:jar:linux-%{_target_cpu}: __default
%mvn_package :netty-transport-native-epoll:jar:linux-%{_target_cpu}: __default
%mvn_package :netty-transport-native-io_uring:jar:linux-%{_target_cpu}: __default

%build -p
export JAVA_HOME=%{java_home}
# The public codec API comes from brotli-devel. The JNI bridge also
# includes the upstream dictionary layout header.
native=brotli/natives/linux-%{_target_cpu}/src/main/resources/lib/linux-%{_target_cpu}
mkdir -p "$native"
%{__cxx} %{build_cxxflags} -std=c++17 -fPIC -shared %{build_ldflags} \
    -Wl,-z,defs,-S -I%{java_home}/include -I%{java_home}/include/linux \
    -Ibrotli/brotli/common brotli/natives/src/main/cpp/*.cc -o "$native/libbrotli.so" \
    $(pkg-config --cflags --libs libbrotlicommon libbrotlienc libbrotlidec)

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt NOTICE.jni-util

%files -n brotli4j -f .mfiles-brotli4j
%doc brotli/README.md
%license brotli/LICENSE brotli/NOTICE.txt brotli/LICENSES/*.txt

%changelog
%autochangelog
