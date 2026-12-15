# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           apache-commons-logging
Version:        1.3.5
Release:        %autorelease
Summary:        Logging facade for Java libraries
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-logging/
VCS:            git:https://github.com/apache/commons-logging.git
#!RemoteAsset:  sha256:045d3de9a1516bff40f2918179e8c9e213261303a8cfdf734bc220221226db52
Source0:        %{fedora_source}/commons-logging.tar.zst/sha512/1fa62117a3ef49d1647de36213b4b12a2256a0557bcb6557203b2141afb7b1d64fd8f65135af3b6bc335011f22db43b62d560d75b6bb0b3e64e75ae543ef2dc2/commons-logging.tar.zst
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  xmvn
%endif

%description
Logging facade for Java libraries.

%prep
%autosetup -n downstream/commons-logging
%pom_remove_parent

# Build the standard Java logging implementation supported by the bootstrap toolchain.
rm src/main/java/org/apache/commons/logging/impl/{AvalonLogger,Log4JLogger,Log4jApiLogFactory,LogKitLogger,ServletContextCleaner,Slf4jLogFactory}.java

%build
mkdir classes
find src/main/java -name '*.java' > sources
javac --release 8 -d classes @sources
jar --create --file commons-logging.jar -C classes .
%{?jpb_env} %mvn_artifact pom.xml commons-logging.jar

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
