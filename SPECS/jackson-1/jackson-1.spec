# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# The last upstream 1.x revision includes the post-1.9.13 security fixes.
%global commit 9ac68db819bce7b9546bc4bf1c44f82ca910fa31
Name:           jackson-1
Version:        1.9.13^20171220git9ac68db
Release:        %autorelease
Summary:        Jackson JSON streaming and object mapping for the Codehaus API
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-1
VCS:            git:https://github.com/FasterXML/jackson-1.git
#!RemoteAsset:  sha256:855657de4fa6e9801a61ff4176e9b95448a0e876833e8dc1b4784e96eb2b117f
Source0:        https://codeload.github.com/FasterXML/jackson-1/tar.gz/%{commit}#/%{name}-%{commit}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(joda-time:joda-time)

%description
Jackson 1 provides the original org.codehaus.jackson JSON parser,
generator and data binding classes used by older Hadoop clients.

%prep
%autosetup -n %{name}-%{commit}
# Use the ASL coordinates and the upstream POM templates.
sed -i 's/@VERSION@/%{version}/g' src/maven/jackson-{core,mapper}-asl.pom src/VERSION.txt

%build
mkdir core mapper
find src/java -name '*.java' | sort > core.list
find src/mapper/java -name '*.java' | sort > mapper.list
javac -encoding UTF-8 --release 8 -d core @core.list
javac -encoding UTF-8 --release 8 -cp "core:$(xmvn-resolve joda-time:joda-time)" -d mapper @mapper.list
cp -p src/VERSION.txt core/org/codehaus/jackson/impl/
cp -p src/VERSION.txt mapper/org/codehaus/jackson/map/
for module in core mapper; do
    jar cf "jackson-$module-asl.jar" -C "$module" .
    %mvn_artifact "src/maven/jackson-$module-asl.pom" "jackson-$module-asl.jar"
done

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license release-notes/asl/*

%changelog
%autochangelog
