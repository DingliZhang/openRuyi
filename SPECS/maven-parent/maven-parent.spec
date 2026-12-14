# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global parent_url https://archive.apache.org/dist/maven/pom

Name:           maven-parent
Version:        50
Release:        %autorelease
Summary:        Apache Maven project parent POMs
License:        Apache-2.0
URL:            https://maven.apache.org/pom/maven/
VCS:            git:https://github.com/apache/maven-parent.git
#!RemoteAsset:  sha256:6cc249df513c6751b13274470023294b4f5a3e330d39ba6e314d06a6a1d455a7
Source0:        %{parent_url}/maven-parent-%{version}-source-release.zip
#!RemoteAsset:  sha256:e54ff364745e6934fd5e2b7ec4fa392281e7cdea8b80075f55e29dd2e02c5fd6
Source24:       %{parent_url}/maven-parent-24-source-release.zip
#!RemoteAsset:  sha256:cb7284197a62a35ef654b629dbf62388406fe097e01a2b55f7a02407207b4e05
Source34:       %{parent_url}/maven-parent-34-source-release.zip
#!RemoteAsset:  sha256:d3b69635c8cf7a9a393e14115357ab57d0d9d75183b912e272b92681fdb8960c
Source37:       %{parent_url}/maven-parent-37-source-release.zip
#!RemoteAsset:  sha256:dad9a247804461976f635132ee304a7a7966b68f1fbf4f0074860f8344b97e3e
Source39:       %{parent_url}/maven-parent-39-source-release.zip
#!RemoteAsset:  sha256:9e70e7ee6618ce1740b5c09c6860a8617c51a1738b754063076a44f00a81dd4f
Source40:       %{parent_url}/maven-parent-40-source-release.zip
#!RemoteAsset:  sha256:2614369bc2ea8ab0a17693be5d72c8bde0aaca82edcf295984b7d2075dd78992
Source41:       %{parent_url}/maven-parent-41-source-release.zip
#!RemoteAsset:  sha256:71839a357c1f972012821d9fc6590cc2b1caf44b3dcda99da1e042934633f7cf
Source45:       %{parent_url}/maven-parent-45-source-release.zip
#!RemoteAsset:  sha256:6a625c84c439a834d1e6cf4a1c69edc1e8d32bfae96236542a931fc73e03fa02
Source47:       %{parent_url}/maven-parent-47-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

# These POMs configure build plugins for inheriting projects. Require their
# external parents and imported BOM explicitly, without requiring the
# descriptor plugin to install its own parent.
%global __requires_exclude_from ^%{_datadir}/maven-metadata/%{name}[.]xml$

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:14)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache:apache:pom:27)
BuildRequires:  mvn(org.apache:apache:pom:29)
BuildRequires:  mvn(org.apache:apache:pom:30)
BuildRequires:  mvn(org.apache:apache:pom:31)
BuildRequires:  mvn(org.apache:apache:pom:35)
BuildRequires:  mvn(org.apache:apache:pom:37)
BuildRequires:  mvn(org.apache:apache:pom:40)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.13.1)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.4)
BuildRequires:  unzip
Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:14)
Requires:       mvn(org.apache:apache:pom:23)
Requires:       mvn(org.apache:apache:pom:27)
Requires:       mvn(org.apache:apache:pom:29)
Requires:       mvn(org.apache:apache:pom:30)
Requires:       mvn(org.apache:apache:pom:31)
Requires:       mvn(org.apache:apache:pom:35)
Requires:       mvn(org.apache:apache:pom:37)
Requires:       mvn(org.apache:apache:pom:40)
Requires:       mvn(org.junit:junit-bom:pom:5.13.1)
Requires:       mvn(org.junit:junit-bom:pom:5.14.2)
Requires:       mvn(org.junit:junit-bom:pom:5.14.4)

Obsoletes:      maven-parent-24 < 25
Obsoletes:      maven-parent-34 < 35
Obsoletes:      maven-parent-37 < 38
Obsoletes:      maven-parent-39 < 40
Obsoletes:      maven-parent-40 < 41
Obsoletes:      maven-parent-41 < 42
Obsoletes:      maven-parent-47 < 48

%description
Apache Maven parent POMs for plugins, shared components, extensions,
skins, resource bundles, Doxia tools and documentation.

%prep
%setup -q -c -a 24 -a 34 -a 37 -a 39 -a 40 -a 41 -a 45 -a 47
%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" maven-parent-24
for v in 34 37 39 40 41 45 47 %{version}; do
    pushd "maven-parent-$v"
    # Keep pluginManagement and the descriptor goal for downstream projects.
    plugins='maven-checkstyle-plugin maven-enforcer-plugin apache-rat-plugin'
    case $v in
        34) plugins="$plugins plexus-component-metadata" ;;
        39) plugins="$plugins spotless-maven-plugin" ;;
        45|47|50) plugins="$plugins maven-site-plugin maven-dependency-plugin" ;;
    esac
    for plugin in $plugins; do
        %pom_xpath_remove -rf "pom:build/pom:plugins/pom:plugin[pom:artifactId='$plugin']"
    done
    if [ -d apache-resource-bundles ]; then
        %pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-remote-resources-plugin']" apache-resource-bundles
    fi
    if [ "$v" -ge 40 ]; then
        %pom_xpath_remove -rf "pom:profiles/pom:profile/pom:build/pom:plugins/pom:plugin[pom:artifactId='spotless-maven-plugin']"
    fi
    popd
done
for dir in maven-parent-*; do
    install -Dpm 0644 "$dir/NOTICE" "notices/$dir-NOTICE"
done

%build
# The module list changes between releases. Register each POM at its own
# version, including the separate documentation parents introduced in 45.
for dir in maven-parent-*; do
    v=${dir#maven-parent-}
    if [ "$v" = "%{version}" ]; then
        %mvn_compat_version "*:*:pom:$v" "" "$v"
    else
        %mvn_compat_version "*:*:pom:$v" "$v"
    fi
    for pom in "$dir"/pom.xml "$dir"/*/pom.xml "$dir"/docs/*/pom.xml; do
        if [ -f "$pom" ]; then
            %mvn_artifact -Dtype=pom "$pom"
        fi
    done
done

%files -f .mfiles
%doc maven-parent-%{version}/README.md
%license maven-parent-%{version}/LICENSE notices

%changelog
%autochangelog
