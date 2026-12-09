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
# The upstream Java source archive includes the generated descriptor classes.
# Use the Aliyun Maven Central mirror for downloads by the build service.
#!RemoteAsset:  sha256:cc1258607ad776853e42397f06cb05053c26910910f7d8fc6a735b9a97001519
Source1:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-java/%{version}/protobuf-java-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip

%description
Protocol Buffers 2.5 Java classes for older Hadoop and HBase modules
that still use the 2.5-generated Java API.

%prep
%autosetup -n protobuf-%{version}
%pom_remove_parent java
install -d java/target/upstream-sources
unzip -q %{SOURCE1} -d java/target/upstream-sources

%build
install -d java/target/classes/META-INF
find java/target/upstream-sources/com -type f -name '*.java' -print | \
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
