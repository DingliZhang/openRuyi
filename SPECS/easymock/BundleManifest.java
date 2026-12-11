// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import aQute.bnd.osgi.Analyzer;
import aQute.bnd.osgi.Jar;
import aQute.bnd.version.Version;
import java.io.File;
import java.util.Arrays;
import java.util.jar.Attributes;

class BundleManifest {
    public static void main(String[] args) throws Exception {
        var version = new Version(args[1]);
        String ownPackageRange = "[" + version.getMajor() + "." + version.getMinor() + ","
                + (version.getMajor() + 1) + ")";
        try (var analyzer = new Analyzer(); var archive = new Jar(new File(args[0]))) {
            analyzer.setJar(archive);
            analyzer.setClasspath(Arrays.stream(args[2].split(File.pathSeparator))
                    .map(File::new).toArray(File[]::new));
            analyzer.setProperty("Bundle-SymbolicName", "org.easymock");
            analyzer.setProperty("Bundle-Version", args[1]);
            analyzer.setProperty("Bundle-Name", "EasyMock");
            analyzer.setProperty("Bundle-Vendor", "EasyMock contributors");
            analyzer.setProperty("Bundle-License", "https://www.apache.org/licenses/LICENSE-2.0.txt");
            analyzer.setProperty("Bundle-Description",
                    "EasyMock provides an easy way to create Mock Objects for interfaces and classes generating them on the fly");
            analyzer.setProperty("Export-Package", "org.easymock.*;version=" + version);
            analyzer.setProperty("Import-Package",
                    "org.easymock.*;version=\"" + ownPackageRange + "\","
                            + "net.bytebuddy.*;resolution:=optional,org.objectweb.asm.*,org.objenesis;resolution:=optional");
            analyzer.setProperty("-reproducible", "true");
            var existing = archive.getManifest().getMainAttributes();
            var manifest = analyzer.calcManifest();
            if (!analyzer.getErrors().isEmpty()) {
                throw new IllegalStateException(analyzer.getErrors().toString());
            }
            manifest.getMainAttributes().keySet().removeIf(name ->
                    !Attributes.Name.MANIFEST_VERSION.equals(name) && existing.containsKey(name));
            manifest.getMainAttributes().remove(new Attributes.Name("Bnd-LastModified"));
            manifest.getEntries().clear();
            manifest.write(System.out);
        }
    }
}
