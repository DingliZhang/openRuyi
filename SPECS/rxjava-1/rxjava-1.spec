# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rxjava-1
Version:        1.3.8
Release:        %autorelease
Summary:        Reactive extensions for the Java virtual machine
License:        Apache-2.0
URL:            https://github.com/ReactiveX/RxJava
VCS:            git:https://github.com/ReactiveX/RxJava.git
#!RemoteAsset:  sha256:7737f75ee0df9e150c6fe1cf68d669ad25e4217811f3c065632599096e7d5506
Source0:        https://codeload.github.com/ReactiveX/RxJava/tar.gz/refs/tags/v%{version}#/rxjava-%{version}.tar.gz
#!RemoteAsset:  sha256:96fdaec881d636743b667d1974ad3fddd384137b3c7038f28f9720c16216002e
Source1:        https://maven.aliyun.com/repository/central/io/reactivex/rxjava/%{version}/rxjava-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
RxJava provides Observable, Single and Completable types for composing
asynchronous and event-based programs on the Java virtual machine.

%prep
%autosetup -n RxJava-%{version}
# Resolve the wildcard explicitly with current javac.
sed -i "s/return from(future).subscribeOn(scheduler);/return Single.<T>from(future).subscribeOn(scheduler);/" src/main/java/rx/Single.java

%build
mkdir classes
find src/main/java -name '*.java' | sort > sources
# RxJava uses sun.misc.Unsafe on JDKs that provide it.
javac -encoding UTF-8 -source 8 -target 8 -d classes @sources
jar --create --file rxjava.jar -C classes .
%mvn_artifact %{SOURCE1} rxjava.jar
# Preserve the path embedded in existing Hadoop timeline service installations.
%mvn_file io.reactivex:rxjava rxjava/rxjava

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
