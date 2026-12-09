# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_commit 7a76723056dd9092b88032526b8bfa16058e0315
%global artifact_version 8.10.0-ververica-1.0
%global java_home       %{_libdir}/jvm/java-25-openjdk

# The native library is loaded by this package's Java classes.
%global __provides_exclude_from ^%{_libdir}/librocksdbjni\\.so$

Name:           frocksdbjni
Version:        8.10.0.ververica.1.0
Release:        %autorelease
Summary:        FRocksDB Java bindings for Apache Flink
License:        (Apache-2.0 OR GPL-2.0-only) AND BSD-3-Clause
URL:            https://github.com/ververica/frocksdb
#!RemoteAsset:  sha256:5323d6005d0d81699bd68cd2856a9a08b7d17bb5413ce0529e68460df706fb76
Source0:        https://github.com/ververica/frocksdb/archive/%{upstream_commit}.tar.gz#/%{name}-%{artifact_version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  ninja
BuildRequires:  cmake(Snappy)
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(liburing)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(zlib)

%description
FRocksDB provides persistent key-value storage for Apache Flink state.
This package contains its Java classes and the Linux JNI library.

%prep
%autosetup -n frocksdb-%{upstream_commit}

# Skip downloads used solely by the upstream JNI test targets.
sed -i '
/^if (DEFINED CUSTOM_DEPS_URL)/,/^if(.*CMAKE_VERSION.*VERSION_LESS "3\.11\.4")/ {
    /^if(.*CMAKE_VERSION.*VERSION_LESS "3\.11\.4")/!d
}
' java/CMakeLists.txt

# The main JNI classes do not use the test-only dependency jars.
sed -i 's/INCLUDE_JARS ${ROCKSDBJNI_CLASSES_JAR_FILE} ${JAVA_TESTCLASSPATH}//' java/CMakeLists.txt

# The remaining test helper classes are used only by upstream JNI tests.
sed -i '\#src/test/java/.*/\(NativeComparatorWrapperTest\|RocksDBExceptionTest\|TestableEventListener\|WriteBatchTest\|RocksNativeLibraryResource\|CapturingWriteBatchHandler\|WriteBatchGetter\)\.java#d' java/CMakeLists.txt
sed -i '/\(native_comparator_wrapper_test\|rocksdb_exception_test\|testable_event_listener\|write_batch_test\)\.cc/d' java/CMakeLists.txt

sed -i '1i #include <cstdint>' db/blob/blob_file_meta.h
sed 's/\${FROCKSDB_JAVA_VERSION}/%{artifact_version}/' java/pom.xml.template > java/pom.xml

%build
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
%cmake -G Ninja \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DCMAKE_SKIP_RPATH=ON \
    -DCMAKE_CXX_FLAGS='-include cstdint' \
    -DCMAKE_JAVA_COMPILE_FLAGS='--release;8' \
    -DPORTABLE=ON \
    -DFAIL_ON_WARNINGS=OFF \
    -DROCKSDB_BUILD_SHARED=OFF \
    -DWITH_JNI=ON \
    -DWITH_TESTS=OFF \
    -DWITH_BENCHMARK_TOOLS=OFF \
    -DWITH_CORE_TOOLS=OFF \
    -DWITH_TOOLS=OFF \
    -DWITH_GFLAGS=OFF \
    -DWITH_BZ2=ON \
    -DWITH_LZ4=ON \
    -DWITH_SNAPPY=ON \
    -DWITH_ZLIB=ON \
    -DWITH_ZSTD=ON \
    -DWITH_LIBURING=ON
%cmake_build --target rocksdbjni_classes rocksdbjni

%mvn_compat_version com.ververica:%{name} %{artifact_version}
%mvn_artifact java/pom.xml %{__cmake_builddir}/java/rocksdbjni_classes.jar

%install
%mvn_install
install -Dpm 0755 %{__cmake_builddir}/java/librocksdbjni.so %{buildroot}%{_libdir}/librocksdbjni.so

%check
export JAVA_HOME=%{java_home}
export PATH="$JAVA_HOME/bin:$PATH"
cat > %{__cmake_builddir}/DbRoundTrip.java <<'JAVA'
import java.util.Arrays;
import org.rocksdb.Options;
import org.rocksdb.RocksDB;

class DbRoundTrip {
    public static void main(String[] args) throws Exception {
        RocksDB.loadLibrary();
        byte[] key = {1, 2, 3};
        byte[] value = {4, 5, 6};
        try (Options options = new Options().setCreateIfMissing(true);
             RocksDB db = RocksDB.open(options, args[0])) {
            db.put(key, value);
            if (!Arrays.equals(value, db.get(key))) {
                throw new AssertionError("Unexpected value read from the database");
            }
        }
    }
}
JAVA
java -Djava.library.path=%{buildroot}%{_libdir} \
    -cp %{__cmake_builddir}/java/rocksdbjni_classes.jar \
    %{__cmake_builddir}/DbRoundTrip.java "$PWD/%{__cmake_builddir}/jni-smoke-db"

%files -f .mfiles
%doc README.md
%license COPYING LICENSE.Apache LICENSE.leveldb
%{_libdir}/librocksdbjni.so

%changelog
%autochangelog
