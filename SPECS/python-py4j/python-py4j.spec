# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname py4j

Name:           python-%{srcname}
Version:        0.10.9.9
Release:        %autorelease
Summary:        Dynamic access to Java objects from Python
License:        BSD-3-Clause
URL:            https://www.py4j.org/
VCS:            git:https://github.com/bartdag/py4j.git
#!RemoteAsset:  sha256:89ff49f7ceee825a827f24010a0f7d6237b9b8c499050d6b0d5cd4c429aa4cbb
Source0:        https://codeload.github.com/bartdag/py4j/tar.gz/refs/tags/%{version}#/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l
BuildOption(install):  py4j

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)

Requires:       mvn(net.sf.py4j:py4j) = %{version}
Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Py4J enables Python programs to dynamically access Java objects in a Java
virtual machine.

%package -n py4j
Summary:        Java gateway for Py4J

%description -n py4j
The Java gateway exposes Java objects and callbacks to Python applications.

%prep
%autosetup -n %{srcname}-%{version}
find . -name '*.jar' -delete

# The release tag predates the version bump in the published archives.
sed -i "s/^__version__ = .*/__version__ = '%{version}'/" py4j-python/src/py4j/version.py
%pom_xpath_set pom:project/pom:version %{version} py4j-java
%pom_remove_parent py4j-java
%pom_remove_plugin :nexus-staging-maven-plugin py4j-java
%pom_remove_plugin :maven-source-plugin py4j-java
%pom_remove_plugin :maven-javadoc-plugin py4j-java
%pom_remove_plugin :maven-gpg-plugin py4j-java
%pom_remove_dep junit:junit py4j-java
%pom_xpath_set "pom:configuration/pom:source" 8 py4j-java
%pom_xpath_set "pom:configuration/pom:target" 8 py4j-java

# Use the system gateway in place of the copy normally built by Gradle.
sed -i -e '/^os.chdir("py4j-java")/,/^JAR_FILE_PATH =/d' \
    -e '/^    data_files=/d' setup.py

%generate_buildrequires
%pyproject_buildrequires

%build -p
pushd py4j-java
%mvn_file :py4j py4j
%mvn_build -j -f
popd

%install -a
pushd py4j-java
%mvn_install
popd
install -d %{buildroot}%{_datadir}/py4j
ln -s ../java/py4j.jar %{buildroot}%{_datadir}/py4j/py4j%{version}.jar

%files -n py4j -f py4j-java/.mfiles
%license LICENSE.txt

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE.txt
%{_datadir}/py4j/

%changelog
%autochangelog
