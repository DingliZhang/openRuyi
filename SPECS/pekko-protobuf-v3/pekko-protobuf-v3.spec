# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pekko-protobuf-v3
Version:        1.4.0
Release:        %autorelease
Summary:        Apache Pekko shaded Protocol Buffers runtime
License:        BSD-3-Clause
URL:            https://pekko.apache.org/
VCS:            git:https://github.com/apache/pekko.git
Source0:        pom.xml
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.protobuf:protobuf-java) = 4.34.0
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

%description
Shaded Protocol Buffers runtime used by Apache Pekko. The input protobuf-java
artifact is the source-built openRuyi protobuf25-java package; this package
applies the same com.google.protobuf to org.apache.pekko.protobufv3.internal
relocation used by the upstream Pekko build.

%prep
%autosetup -c -T
cp -p %{SOURCE0} pom.xml
cp -p %{SOURCE1} LICENSE

%build
%mvn_build -j -f -- -Dmaven.test.skip=true

%install
%mvn_install

%check
jar tf target/pekko-protobuf-v3_2.12-%{version}.jar | grep -Fx 'org/apache/pekko/protobufv3/internal/ByteString.class'
! jar tf target/pekko-protobuf-v3_2.12-%{version}.jar | grep -q '^com/google/protobuf/'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
