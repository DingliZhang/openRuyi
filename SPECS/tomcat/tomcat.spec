# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tomcat_home %{_datadir}/tomcat
%global tomcat_base %{_localstatedir}/lib/tomcat
%global tomcat_cache %{_localstatedir}/cache/tomcat
%global tomcat_log %{_localstatedir}/log/tomcat
%global ecj_version 4.41
%global ecj_release 202608281142
%global bnd_version 7.4.0
%global daemon_version 1.6.1
%global migration_version 1.0.13

# Fetch upstream build and runtime JARs through the Maven Central mirror used by OBS.
%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           tomcat
Version:        11.0.29
Release:        %autorelease
Summary:        Servlet and Jakarta Pages container
License:        Apache-2.0 AND EPL-2.0 AND CDDL-1.0
URL:            https://tomcat.apache.org/
VCS:            git:https://github.com/apache/tomcat.git
#!RemoteAsset:  sha256:1b843725aa72c02f3b857c52a6ad6f311ed03c9916aee395d75a4967ca6b4771
Source0:        https://archive.apache.org/dist/tomcat/tomcat-11/v%{version}/src/apache-tomcat-%{version}-src.tar.gz
#!RemoteAsset:  sha256:74c93172475fee0cd4e6eefb44233516dd40525642da35d009146d97ea598229
Source1:        https://archive.eclipse.org/eclipse/downloads/drops4/R-%{ecj_version}-%{ecj_release}/ecj-%{ecj_version}.jar
#!RemoteAsset:  sha256:43c28b57fb2ee536fb4dfcf4af518243b4e2f940afc23f3c7e1d97401ed10826
Source2:        %{maven_central_mirror}/biz/aQute/bnd/biz.aQute.bnd/%{bnd_version}/biz.aQute.bnd-%{bnd_version}.jar
#!RemoteAsset:  sha256:83e1ac15d84d9acf9158fde381a3046334365c39d69e3257b8254002ccc232af
Source3:        %{maven_central_mirror}/commons-daemon/commons-daemon/%{daemon_version}/commons-daemon-%{daemon_version}.jar
#!RemoteAsset:  sha256:9bab60b247930663924d3abb8332922229da766d60cfd6b8d251a4668771e708
Source4:        %{maven_central_mirror}/org/apache/tomcat/jakartaee-migration/%{migration_version}/jakartaee-migration-%{migration_version}-shaded.jar
Source5:        tomcat.service
Source6:        tomcat.sysusers

BuildArch:      noarch
BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  systemd-rpm-macros

Provides:       bundled(commons-daemon) = %{daemon_version}
Provides:       bundled(ecj) = %{ecj_version}
Provides:       bundled(jakartaee-migration) = %{migration_version}

Requires:       java-headless
Requires(post): systemd
Requires(preun): systemd
Requires(postun): systemd

%description
Apache Tomcat implements Jakarta Servlet, Pages, Expression Language,
WebSocket, and Authentication. This package includes the server, the
default web application, and a systemd service.

%prep
%autosetup -n apache-tomcat-%{version}-src

# systemd stops the server using SIGTERM.
sed -i 's/<Server port="8005" shutdown="SHUTDOWN">/<Server port="-1">/' conf/server.xml

%build
ant -nouserlib -Dexecute.download=false \
    -Djdt.jar=%{SOURCE1} -Dbnd.jar=%{SOURCE2} \
    -Dcommons-daemon.jar=%{SOURCE3} -Dmigration-lib.jar=%{SOURCE4} deploy

%install
install -d %{buildroot}%{tomcat_home}/bin %{buildroot}%{tomcat_home}/lib %{buildroot}%{tomcat_home}/webapps
install -d %{buildroot}%{_sysconfdir}/tomcat
install -d %{buildroot}%{tomcat_base}/webapps
install -d %{buildroot}%{tomcat_cache}/temp %{buildroot}%{tomcat_cache}/work
install -d %{buildroot}%{tomcat_log}

install -pm 0755 -t %{buildroot}%{tomcat_home}/bin \
    output/build/bin/catalina.sh output/build/bin/setclasspath.sh output/build/bin/configtest.sh \
    output/build/bin/digest.sh output/build/bin/migrate.sh output/build/bin/version.sh
install -pm 0644 -t %{buildroot}%{tomcat_home}/bin output/build/bin/*.jar
install -pm 0644 -t %{buildroot}%{tomcat_home}/lib output/build/lib/*.jar
install -pm 0640 -t %{buildroot}%{_sysconfdir}/tomcat output/build/conf/*
cp -pr output/build/webapps/ROOT %{buildroot}%{tomcat_home}/webapps/
ln -sr %{buildroot}%{_sysconfdir}/tomcat %{buildroot}%{tomcat_base}/conf
ln -sr %{buildroot}%{tomcat_log} %{buildroot}%{tomcat_base}/logs
ln -sr %{buildroot}%{tomcat_cache}/temp %{buildroot}%{tomcat_base}/temp
ln -sr %{buildroot}%{tomcat_cache}/work %{buildroot}%{tomcat_base}/work
ln -sr %{buildroot}%{tomcat_home}/webapps/ROOT %{buildroot}%{tomcat_base}/webapps/ROOT

install -Dpm 0644 %{SOURCE5} %{buildroot}%{_unitdir}/tomcat.service
install -Dpm 0644 %{SOURCE6} %{buildroot}%{_sysusersdir}/tomcat.conf

%check
CATALINA_HOME="$PWD/output/build" output/build/bin/version.sh | grep -F "Apache Tomcat/%{version}"

%pre
%sysusers_create_package %{name} %{SOURCE6}

%post
%systemd_post tomcat.service

%preun
%systemd_preun tomcat.service

%postun
%systemd_postun_with_restart tomcat.service

%files
%doc README.md RELEASE-NOTES
%license LICENSE NOTICE
%{tomcat_home}/
%dir %attr(0750,root,tomcat) %{_sysconfdir}/tomcat
%config(noreplace) %attr(0640,root,tomcat) %{_sysconfdir}/tomcat/*
%dir %{tomcat_base}
%dir %attr(0755,tomcat,tomcat) %{tomcat_base}/webapps
%{tomcat_base}/webapps/ROOT
%{tomcat_base}/conf
%{tomcat_base}/logs
%{tomcat_base}/temp
%{tomcat_base}/work
%dir %{tomcat_cache}
%dir %attr(0750,tomcat,tomcat) %{tomcat_cache}/temp
%dir %attr(0750,tomcat,tomcat) %{tomcat_cache}/work
%dir %attr(0750,tomcat,tomcat) %{tomcat_log}
%{_unitdir}/tomcat.service
%{_sysusersdir}/tomcat.conf

%changelog
%autochangelog
