# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ant
Version:        1.10.15
Release:        %autorelease
Summary:        Apache Ant Java build tool
License:        Apache-2.0
URL:            https://ant.apache.org/
VCS:            git:https://github.com/apache/ant.git
#!RemoteAsset:  sha256:ec9db6ab5d812b803ec82421f7e95527657def3bbc52f9f2da6e0cf22345db85
Source0:        https://github.com/apache/ant/archive/refs/tags/rel/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

Requires:       java-headless

%description
Apache Ant is a Java library and command-line tool that executes build
targets described in XML. This package contains the core task library and
launcher.

%prep
%autosetup -n ant-rel-%{version}

%build
export JAVA_HOME=%{java_home}
bash ./bootstrap.sh
bash ./build.sh -Dbuild.compiler.source=8 -Dbuild.compiler.target=8 jars

%mvn_file :ant ant/ant
%mvn_file :ant-launcher ant/ant-launcher
%mvn_artifact src/etc/poms/pom.xml
%mvn_artifact src/etc/poms/ant/pom.xml build/lib/ant.jar
%mvn_artifact src/etc/poms/ant-launcher/pom.xml build/lib/ant-launcher.jar

%install
%mvn_install

install -dm 0755 %{buildroot}%{_datadir}/ant/{bin,lib} %{buildroot}%{_bindir}
install -pm 0755 src/script/ant %{buildroot}%{_datadir}/ant/bin/ant
for library in ant ant-launcher; do
    ln -rs "%{buildroot}%{_javadir}/ant/$library.jar" "%{buildroot}%{_datadir}/ant/lib/$library.jar"
done

cat > %{buildroot}%{_bindir}/ant <<'SH'
#!/bin/sh
export ANT_HOME=${ANT_HOME:-%{_datadir}/ant}
exec %{_datadir}/ant/bin/ant "$@"
SH
chmod 0755 %{buildroot}%{_bindir}/ant

%check
export JAVA_HOME=%{java_home}
cat > ant-smoke.xml <<'XML'
<project default="verify">
  <target name="verify">
    <echo file="ant-smoke.txt">openRuyi</echo>
  </target>
</project>
XML
ANT_HOME=%{buildroot}%{_datadir}/ant %{buildroot}%{_datadir}/ant/bin/ant -f ant-smoke.xml
grep -Fx 'openRuyi' ant-smoke.txt

%files -f .mfiles
%doc README
%license LICENSE NOTICE
%{_bindir}/ant
%{_datadir}/ant/

%changelog
%autochangelog
