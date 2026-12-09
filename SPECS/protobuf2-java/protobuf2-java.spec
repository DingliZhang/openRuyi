# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           protobuf2-java
Version:        2.5.0
Release:        %autorelease
Summary:        Java runtime for Protocol Buffers 2.5
License:        BSD-3-Clause
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:c55aa3dc538e6fd5eaf732f4eb6b98bdcb7cedb5b91d3b5bdcf29c98c293f58e
Source0:        https://github.com/protocolbuffers/protobuf/releases/download/v%{version}/protobuf-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  config
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  maven-local

%description
Protocol Buffers 2.5 Java classes for older Hadoop and HBase modules
that still use the 2.5-generated Java API.

%prep
%autosetup -n protobuf-%{version}
cp -p %{_bindir}/config.guess %{_bindir}/config.sub .

%build
%set_build_flags
CXXFLAGS="$CXXFLAGS -std=c++11"

# Build the matching generator for DescriptorProtos.java.
%configure --disable-shared --enable-static
%make_build -C src protoc

install -d java/target/generated-sources java/target/classes/META-INF
src/protoc -I src --java_out=java/target/generated-sources src/google/protobuf/descriptor.proto
find java/src/main/java java/target/generated-sources -type f -name '*.java' -print | \
    LC_ALL=C sort > java/target/sources
javac --release 8 -encoding UTF-8 -d java/target/classes @java/target/sources
install -pm 0644 COPYING.txt java/target/classes/META-INF/
jar --create --file java/target/protobuf-java.jar -C java/target/classes .

%mvn_compat_version com.google.protobuf:protobuf-java %{version}
%mvn_artifact java/pom.xml java/target/protobuf-java.jar

%install
%mvn_install

%check
cat > DescriptorRoundTrip.java <<'JAVA'
import com.google.protobuf.DescriptorProtos.FileDescriptorProto;

class DescriptorRoundTrip {
    public static void main(String[] args) throws Exception {
        var descriptor = FileDescriptorProto.newBuilder().setName("smoke.proto").build();
        if (!descriptor.equals(FileDescriptorProto.parseFrom(descriptor.toByteArray()))) {
            throw new AssertionError("descriptor round trip");
        }
    }
}
JAVA
java -cp java/target/protobuf-java.jar DescriptorRoundTrip.java

%files -f .mfiles
%doc java/README.txt
%license COPYING.txt

%changelog
%autochangelog
