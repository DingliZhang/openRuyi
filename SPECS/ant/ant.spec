# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global ant_home %{_datadir}/ant

Name:           ant
Version:        1.10.18
Release:        %autorelease
Summary:        Java build automation tool
License:        Apache-2.0
URL:            https://ant.apache.org/
VCS:            git:https://github.com/apache/ant.git
#!RemoteAsset:  sha256:a615c40df1812ddc2d7ab864b04aff4a02703a4c2da65b92fbf40b940129db33
Source0:        https://archive.apache.org/dist/ant/source/apache-ant-%{version}-src.tar.gz
BuildArch:      noarch

# Compare explicit ZIP compression levels with system zlib-ng.
# https://github.com/apache/ant/pull/239
Patch0:         2000-tests-compare-explicit-zip-compression-levels.patch

BuildRequires:  java-devel

Requires:       coreutils
Requires:       java-devel
Requires:       sed
Requires:       which

%description
Apache Ant is a Java build tool that reads XML build files. Its tasks
compile Java sources, run tests, create archives, and automate other build
steps. Projects can extend Ant with their own tasks.

%package        doc
Summary:        Apache Ant user manual

%description    doc
The HTML manual for Apache Ant, including its build file syntax, tasks,
and usage examples.

%prep
%autosetup -n apache-ant-%{version} -p1

%build
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
sh ./build.sh -Doffline=true jars

%install
install -d %{buildroot}%{ant_home}/bin %{buildroot}%{ant_home}/lib %{buildroot}%{_bindir}
install -pm 0755 src/script/ant src/script/antRun %{buildroot}%{ant_home}/bin/

# Install the Ant runtime and compiled task adapters.
install -pm 0644 -t %{buildroot}%{ant_home}/lib \
    build/lib/ant.jar build/lib/ant-launcher.jar \
    build/lib/ant-imageio.jar build/lib/ant-jmf.jar build/lib/ant-swing.jar \
    build/lib/ant-junit.jar build/lib/ant-junit4.jar build/lib/ant-junitlauncher.jar

# Launch Ant from its installation directory through either system bin path.
cat > %{buildroot}%{_bindir}/ant <<'EOF'
#!/bin/sh
exec '%{ant_home}/bin/ant' "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/ant

%check
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
sh ./build.sh -Doffline=true run-tests
env -u ANT_HOME %{buildroot}%{ant_home}/bin/ant --noconfig -nouserlib -version

%files
%license LICENSE NOTICE
%doc README WHATSNEW
%{_bindir}/ant
%{ant_home}/

%files doc
%license LICENSE NOTICE
%doc manual

%changelog
%autochangelog
