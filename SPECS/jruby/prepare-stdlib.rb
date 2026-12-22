# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-License-Identifier: MulanPSL-2.0

# Adapt the installation step of JRuby lib/pom.rb to unpacked release sources.
require 'rubygems'
require 'rubygems/installer'
require 'rubygems/package'
require 'fileutils'
require 'jruby/commands'

home, sources = ARGV.map { |p| File.expand_path(p) }
shared = File.join(home, 'lib/ruby/gems/shared')
FileUtils.mkdir_p File.join(shared, 'specifications/default')

extensions = {
  'nkf' => ['lib/nkf.jar'],
  'strscan' => ['lib/strscan.jar'],
  'stringio' => ['lib/stringio.jar'],
  'io-wait' => ['lib/io/wait.jar'],
  'cgi' => ['lib/cgi/escape.jar'],
  'jruby-readline' => ['lib/readline.jar'],
  'jruby-openssl' => ['lib/jopenssl.jar'],
  'psych' => ['lib/psych.jar'],
  'racc' => ['lib/racc/cparse-jruby.jar'],
  'json' => ['lib/json/ext/generator.jar', 'lib/json/ext/parser.jar']
}

File.foreach(File.join(sources, 'list')) do |line|
  name, version, kind = line.split
  path = name == 'bundler' ? 'rubygems-update/bundler' : name
  Dir.chdir(File.join(sources, path)) do
    file = { 'english' => 'English', 'json' => 'json-java', 'jruby-readline' => 'readline' }.fetch(name, name)
    if File.file?('source.gem')
      spec = Gem::Package.new('source.gem').spec
      spec.dependencies.reject! { |dep| dep.name == 'ffi-binary-libfixposix' }
    else
      spec = Gem::Specification.load(File.expand_path("#{file}.gemspec"))
    end
    raise "Invalid gem specification for #{name}" unless spec && spec.name == name && spec.version.to_s == version

    # Only the JRuby implementation is used, even for gems with C extensions.
    spec.extensions = []
    spec.files = Dir['lib/**/*'].select { |entry| File.file?(entry) }
    spec.files += extensions.fetch(name, [])
    spec.executables.each do |exe|
      source = File.join(spec.bindir, exe)
      dest = File.join(shared, 'gems', spec.full_name, spec.bindir)
      FileUtils.mkdir_p dest
      FileUtils.cp(source, dest)
      next if name == 'rubygems-update'
      installer = Gem::Installer.for_spec(spec, install_dir: shared, env_shebang: true)
      installer.generate_bin_script(exe, File.join(home, 'bin'))
    end
    dir = File.join(shared, 'specifications')
    dir = File.join(dir, 'default') if kind == 'default'
    File.write(File.join(dir, spec.spec_name), spec.to_ruby)
  end
end

JRuby::Commands.generate_dir_info(home)
