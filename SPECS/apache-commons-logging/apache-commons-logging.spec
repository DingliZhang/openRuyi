# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1

Name:           apache-commons-logging
Version:        1.4.0
Release:        %autorelease
Summary:        Logging facade for Java libraries
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-logging/
VCS:            git:https://github.com/apache/commons-logging.git
#!RemoteAsset:  sha256:be9e34dbcfb42c131a749933556e2cb3be8eb06f0149e7605360039e3e715418
Source0:        https://codeload.github.com/apache/commons-logging/tar.gz/refs/tags/rel/commons-logging-%{version}#/%{name}-%{version}.tar.gz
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
%autosetup -n commons-logging-rel-commons-logging-%{version}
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
