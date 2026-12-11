// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import aQute.bnd.osgi.Analyzer;
import aQute.bnd.osgi.Jar;
import java.io.File;
import java.util.Arrays;

class BundleManifest {
    public static void main(String[] args) throws Exception {
        String component = args[1];
        try (var analyzer = new Analyzer(); var archive = new Jar(new File(args[0]))) {
            analyzer.setJar(archive);
            analyzer.setClasspath(Arrays.stream(args[3].split(File.pathSeparator))
                    .map(File::new).toArray(File[]::new));
            analyzer.setProperty("Bundle-SymbolicName", "org.apache.velocity.engine-" + component);
            analyzer.setProperty("Bundle-Version", args[2]);
            analyzer.setProperty("Bundle-Name", "Apache Velocity - "
                    + ("core".equals(component) ? "Engine" : "JSR 223 Scripting"));
            analyzer.setProperty("Bundle-Vendor", "The Apache Software Foundation");
            analyzer.setProperty("Bundle-License", "https://www.apache.org/licenses/LICENSE-2.0.txt");
            analyzer.setProperty("Bundle-DocURL", "https://www.apache.org/");
            analyzer.setProperty("Export-Package", "org.apache.velocity.*");
            analyzer.setProperty("Import-Package", "*");
            analyzer.setProperty("-reproducible", "true");
            var manifest = analyzer.calcManifest();
            if (!analyzer.getErrors().isEmpty()) {
                throw new IllegalStateException(analyzer.getErrors().toString());
            }
            manifest.write(System.out);
        }
    }
}
