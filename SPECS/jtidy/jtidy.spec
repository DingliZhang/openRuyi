# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version r%{version}
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jtidy
Version:        938
Release:        %autorelease
Summary:        HTML syntax checker and parser for Java
License:        Zlib
URL:            https://jtidy.sourceforge.net/
# Maven Central mirror used by the build service.
#!RemoteAsset:  sha256:bde3ea2929bfa90214948717a4e87def90b7f74cbbf1780ea409fae6ae0936d0
Source0:        %{maven_central_mirror}/net/sf/jtidy/%{name}/%{upstream_version}/%{name}-%{upstream_version}-sources.jar
#!RemoteAsset:  sha256:842738466999d276fa47c2f519514f577b1e5db067ca856057dfd524b9ac6770
Source1:        %{maven_central_mirror}/net/sf/jtidy/%{name}/%{upstream_version}/%{name}-%{upstream_version}.pom
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.ant:ant)

%description
JTidy parses and normalizes HTML and exposes the resulting document
through the Java DOM API. It also includes an Ant task.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}

%build
install -d target/classes/META-INF
find org -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding ISO-8859-1 -cp "$(xmvn-resolve org.apache.ant:ant)" \
    -d target/classes @target/sources
find org -type f -name '*.properties' -exec cp --parents -p {} target/classes/ \;
cp -p jtidy.properties target/classes/
install -pm 0644 META-INF/LICENSE.txt target/classes/META-INF/
jar --create --file target/%{name}.jar -C target/classes .
%mvn_compat_version net.sf.jtidy:jtidy %{upstream_version}
%mvn_artifact %{SOURCE1} target/%{name}.jar

%install
%mvn_install

%check
cat > test.html <<'HTML'
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html><head><title>JTidy</title></head><body><p>openRuyi</p></body></html>
HTML
java -cp target/%{name}.jar org.w3c.tidy.Tidy -q test.html > formatted.html
grep -F '<p>openRuyi</p>' formatted.html

%files -f .mfiles
%license META-INF/LICENSE.txt

%changelog
%autochangelog
