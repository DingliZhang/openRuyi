# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global home_dir %{_libexecdir}/tomcat
%global base_dir %{_sharedstatedir}/tomcat

Name:           tomcat
Version:        11.0.30
Release:        %autorelease
Summary:        Apache Tomcat Jakarta Servlet and Pages server
License:        Apache-2.0 AND CDDL-1.0
URL:            https://tomcat.apache.org/
VCS:            git:https://github.com/apache/tomcat.git
#!RemoteAsset:  sha256:205da47e01f8c1bd8e20f38d714c3cb0959ce79bd93d4faf33da92e8d5e91dac
Source0:        https://archive.apache.org/dist/tomcat/tomcat-11/v%{version}/src/apache-tomcat-%{version}-src.tar.gz
Source1:        tomcat.service
Source2:        tomcat.sysusers
Source3:        tomcat.sh
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:aQute.libg)
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bnd.ant)
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bnd.util)
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(commons-daemon:commons-daemon)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.eclipse.jdt:ecj) >= 3.46.0
BuildRequires:  mvn(org.osgi:org.osgi.dto)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.util.function)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  systemd-rpm-macros
BuildRequires:  tomcat-jakartaee-migration
Requires:       java-headless
Requires:       mvn(commons-daemon:commons-daemon)
Requires:       mvn(org.eclipse.jdt:ecj) >= 3.46.0
Requires:       tomcat-jakartaee-migration
Requires:       %{name}-lib = %{version}-%{release}

%description
Apache Tomcat provides a Jakarta Servlet container, the Jasper Pages
compiler, WebSocket endpoints and a JDBC connection pool. This package
installs the server, its configuration and the default web application.

%package lib
Summary:        Apache Tomcat server libraries and Jakarta APIs

%description lib
Catalina, Coyote, Jasper, Jakarta APIs and supporting libraries for
applications that integrate with Tomcat.

%package embed
Summary:        Embedded Tomcat libraries

%description embed
These libraries let Java applications embed the Tomcat container,
Jasper and WebSocket support.

%package admin-webapps
Summary:        Tomcat Manager and Host Manager applications
Requires:       %{name} = %{version}-%{release}

%description admin-webapps
The management applications provide web interfaces for deploying
applications and managing virtual hosts.

%package examples
Summary:        Apache Tomcat example web applications
Requires:       %{name} = %{version}-%{release}

%description examples
Examples demonstrate Jakarta Servlets, Pages and WebSocket endpoints.

%package doc
Summary:        Apache Tomcat documentation

%description doc
The Tomcat manuals describe installation, configuration, deployment
and application development.

%prep
%autosetup -n apache-tomcat-%{version}-src
sed -i 's/@MAVEN.DEPLOY.VERSION@/%{version}/g' res/maven/*.pom

%build
bnd=$(xmvn-resolve biz.aQute.bnd:biz.aQute.bndlib)
bndcp=$(xmvn-resolve -c biz.aQute.bnd:biz.aQute.bnd.ant biz.aQute.bnd:aQute.libg \
    biz.aQute.bnd:biz.aQute.bnd.util biz.aQute.bnd:biz.aQute.bndlib org.slf4j:slf4j-api \
    org.osgi:org.osgi.dto org.osgi:org.osgi.framework org.osgi:org.osgi.resource \
    org.osgi:org.osgi.service.log org.osgi:org.osgi.service.repository \
    org.osgi:org.osgi.util.function org.osgi:org.osgi.util.promise org.osgi:org.osgi.util.tracker)
ecj=$(xmvn-resolve org.eclipse.jdt:ecj)
daemon=$(xmvn-resolve commons-daemon:commons-daemon)
migration=%{_javadir}/tomcat-jakartaee-migration/jakartaee-migration-shaded.jar
test -f "$migration"
%ant -lib "$bndcp" -Dexecute.download=false -Dbnd.jar="$bnd" \
    -Djdt.jar="$ecj" -Dcommons-daemon.jar="$daemon" -Dmigration-lib.jar="$migration" \
    deploy embed-jars

# Link distribution libraries and use the upstream file names in CATALINA_HOME.
cd output/build
ln -sf "$daemon" bin/commons-daemon.jar
ln -sf "$ecj" "lib/${ecj##*/}"
ln -sf "$migration" "lib/${migration##*/}"
cd ../..

# Keep the Java EE Jasper coordinates used by Jetty and HBase unversioned.
%mvn_compat_version 'org.apache.tomcat:*' 11 %{version}
%mvn_package 'org.apache.tomcat:*' lib
%mvn_package 'org.apache.tomcat.embed:*' embed
%mvn_artifact -Dtype=pom res/maven/tomcat.pom
for file in output/build/bin/tomcat-juli.jar output/build/lib/*.jar; do
    if test -L "$file"; then
        continue
    fi
    jar=${file##*/}
    case "$jar" in
        catalina-ssi.jar|catalina-storeconfig.jar|catalina-tribes.jar) artifact=tomcat-${jar#catalina-} ;;
        tomcat-*) artifact=$jar ;;
        *) artifact=tomcat-$jar ;;
    esac
    artifact=${artifact%.jar}
    %mvn_artifact "res/maven/$artifact.pom" "$file"
    echo "${file#output/build/} $artifact" >> server-jars
done
for file in output/embed/tomcat-embed-*.jar; do
    jar=${file##*/}
    %mvn_artifact "res/maven/${jar%.jar}.pom" "$file"
done

%install
%mvn_install
home=%{buildroot}%{home_dir}
base=%{buildroot}%{base_dir}
install -d "$home" "$base" %{buildroot}%{_sysconfdir} %{buildroot}%{_localstatedir}/log/tomcat
cp -a output/build/bin output/build/lib "$home/"
for jar in "$home"/bin/commons-daemon.jar "$home"/lib/{ecj,jakartaee-migration-shaded}.jar; do
    target=$(readlink "$jar")
    ln -srf "%{buildroot}$target" "$jar"
done
cp -a output/build/webapps "$base/"
cp -a output/build/conf %{buildroot}%{_sysconfdir}/tomcat
rm "$home"/bin/*.bat
while read -r file artifact; do
    target="%{_javadir}/%{name}/$artifact-11.jar"
    test -f "%{buildroot}$target"
    ln -srf "%{buildroot}$target" "$home/$file"
done < server-jars
ln -sr %{buildroot}%{_sysconfdir}/tomcat "$base/conf"
ln -sr %{buildroot}%{_localstatedir}/log/tomcat "$base/logs"
install -d "$base/temp" "$base/work"
install -Dpm 0644 %{SOURCE1} %{buildroot}%{_unitdir}/tomcat.service
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_sysusersdir}/tomcat.conf
install -Dpm 0755 %{SOURCE3} %{buildroot}%{_bindir}/tomcat
install -d %{buildroot}%{_docdir}/%{name}
mv "$base/webapps/docs" %{buildroot}%{_docdir}/%{name}/

%pre
%sysusers_create_package %{name} %{SOURCE2}

%post
%systemd_post tomcat.service

%preun
%systemd_preun tomcat.service

%postun
%systemd_postun_with_restart tomcat.service

%files
%doc README.md RUNNING.txt
%license LICENSE NOTICE
%{_bindir}/tomcat
%{_unitdir}/tomcat.service
%{_sysusersdir}/tomcat.conf
%{home_dir}
%attr(0750,root,tomcat) %dir %{_sysconfdir}/tomcat
%config(noreplace) %attr(0640,root,tomcat) %{_sysconfdir}/tomcat/*
%dir %{base_dir}
%{base_dir}/conf
%{base_dir}/logs
%dir %{base_dir}/webapps
%{base_dir}/webapps/ROOT
%attr(0750,tomcat,tomcat) %dir %{base_dir}/temp
%attr(0750,tomcat,tomcat) %dir %{base_dir}/work
%attr(0750,tomcat,tomcat) %dir %{_localstatedir}/log/tomcat

%files lib -f .mfiles-lib
%license LICENSE NOTICE

%files embed -f .mfiles-embed
%license LICENSE NOTICE

%files admin-webapps
%{base_dir}/webapps/host-manager
%{base_dir}/webapps/manager

%files examples
%{base_dir}/webapps/examples

%files doc
%license LICENSE NOTICE
%{_docdir}/%{name}/docs

%changelog
%autochangelog
