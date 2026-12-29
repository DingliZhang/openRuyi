# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global gem_name asciidoctor

Name:           rubygem-%{gem_name}
Version:        2.0.26
Release:        %autorelease
Summary:        AsciiDoc processor for Ruby
License:        MIT
URL:            https://asciidoctor.org/
VCS:            git:https://github.com/asciidoctor/asciidoctor.git
#!RemoteAsset:  sha256:16e3accf1fc206bbd6335848649d7fd65f31d2daa60d85af13d47a8ee4b071c1
Source0:        https://rubygems.org/downloads/%{gem_name}-%{version}.gem
BuildArch:      noarch

BuildRequires:  rubygems

Provides:       rubygem(%{gem_name}) = %{version}
Requires:       rubygems

%description
Asciidoctor converts AsciiDoc documents into HTML, DocBook, manual pages, and
other formats. It provides a Ruby library and a command-line interface.

%prep
%setup -q -c -T
gem unpack %{SOURCE0}

%install
gem_home=$(ruby -e 'print Gem.default_dir')
gem install --local --ignore-dependencies --no-document \
    --install-dir "%{buildroot}$gem_home" \
    --bindir "%{buildroot}%{_bindir}" \
    %{SOURCE0}
sed -i '1s|^#!/usr/bin/env ruby$|#!%{_bindir}/ruby|' \
    "%{buildroot}$gem_home/gems/%{gem_name}-%{version}/bin/asciidoctor"
rm -f "%{buildroot}$gem_home/cache/%{gem_name}-%{version}.gem"
printf '%s\n' "$gem_home/gems/%{gem_name}-%{version}" \
    "$gem_home/specifications/%{gem_name}-%{version}.gemspec" > gem.files

%check
GEM_HOME="%{buildroot}$(ruby -e 'print Gem.default_dir')" \
    %{buildroot}%{_bindir}/asciidoctor --version

%files -f gem.files
%license %{gem_name}-%{version}/LICENSE
%{_bindir}/asciidoctor

%changelog
%autochangelog
