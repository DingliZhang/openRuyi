// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import aQute.bnd.osgi.Analyzer;
import aQute.bnd.osgi.Jar;
import java.io.File;
import java.util.jar.Attributes;

class BundleManifest {
    public static void main(String[] args) throws Exception {
        try (var analyzer = new Analyzer(); var archive = new Jar(new File(args[0]))) {
            analyzer.setJar(archive);
            analyzer.setProperty("Bundle-SymbolicName", "org.apache.commons.commons-collections4");
            analyzer.setProperty("Bundle-Version", args[1] + ".0");
            analyzer.setProperty("Bundle-Name", "Apache Commons Collections");
            analyzer.setProperty("Bundle-Vendor", "The Apache Software Foundation");
            analyzer.setProperty("Bundle-License", "https://www.apache.org/licenses/LICENSE-2.0.txt");
            analyzer.setProperty("Bundle-DocURL", "https://commons.apache.org/proper/commons-collections/");
            analyzer.setProperty("Export-Package", "org.apache.commons.collections4.*;version=" + args[1]);
            analyzer.setProperty("Import-Package", "org.w3c.dom");
            analyzer.setProperty("-nouses", "true");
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
