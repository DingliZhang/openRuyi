# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-service-cm
Version:        1.5.0
Release:        %autorelease
Summary:        OSGi Configuration Admin service API
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:e6aeef0ab54142bcb888afea582b49cd5eebe8fbcc6c24df03b10f8fc85513fd
Source0:        https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.cm/%{version}/org.osgi.service.cm-%{version}-sources.jar
#!RemoteAsset:  sha256:138f758db02fb96705c1e28f229f936ad41c88284b95e2d03e1126a6f0508c4a
Source1:        https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.cm/%{version}/org.osgi.service.cm-%{version}.pom
Source2:        osgi-service-cm.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  unzip

%description
The Configuration Admin API allows OSGi bundles to publish, retrieve and
apply configuration managed by the OSGi framework.

%prep
%autosetup -c -T
install -d src/main/java src/main/resources/META-INF
unzip -q %{SOURCE0} 'org/osgi/*.java' -d src/main/java
unzip -q %{SOURCE0} 'org/osgi/*/packageinfo' -d src/main/resources
unzip -q %{SOURCE0} LICENSE about.html
install -pm 0644 LICENSE src/main/resources/META-INF/
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} bundle.mf

sed -i '/<\/project>/i\  <dependencies>\n    <dependency><groupId>org.osgi</groupId><artifactId>org.osgi.core</artifactId><version>6.0.0</version><scope>provided</scope></dependency>\n    <dependency><groupId>org.osgi</groupId><artifactId>osgi.annotation</artifactId><version>8.1.0</version><scope>provided</scope></dependency>\n  </dependencies>\n  <build><plugins><plugin>\n    <artifactId>maven-jar-plugin</artifactId>\n    <configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>\n  </plugin></plugins></build>' pom.xml

%check
jar tf target/org.osgi.service.cm-%{version}.jar > jar-contents
grep -Fx org/osgi/service/cm/ConfigurationAdmin.class jar-contents
grep -Fx org/osgi/service/cm/ManagedServiceFactory.class jar-contents
grep -Fx org/osgi/service/cm/packageinfo jar-contents
unzip -p target/org.osgi.service.cm-%{version}.jar META-INF/MANIFEST.MF | \
    grep -F 'Export-Package: org.osgi.service.cm;version="1.5"'

%files -f .mfiles
%doc about.html
%license LICENSE

%changelog
%autochangelog
