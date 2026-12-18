# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pdfbox-graphics2d
Version:        3.0.5
Release:        %autorelease
Summary:        Java 2D drawing support for Apache PDFBox
License:        Apache-2.0
URL:            https://github.com/rototor/pdfbox-graphics2d
VCS:            git:https://github.com/rototor/pdfbox-graphics2d.git
#!RemoteAsset:  sha256:55c245c47c9178e94440212649ad4f4a775148bb288457278b1c4ec735374286
Source0:        https://codeload.github.com/rototor/pdfbox-graphics2d/tar.gz/refs/tags/pdfboxgraphics2d-parent-%{version}#/pdfbox-graphics2d-pdfboxgraphics2d-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.pdfbox:pdfbox)

%description
PdfBoxGraphics2D implements the Java Graphics2D API for rendering text,
shapes and images to PDFBox documents.

%prep
%autosetup -n pdfbox-graphics2d-pdfboxgraphics2d-parent-%{version}
%pom_xpath_remove -r "/pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-jar-plugin']|/pom:project/pom:profiles"
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE-2.0.txt

%changelog
%autochangelog
