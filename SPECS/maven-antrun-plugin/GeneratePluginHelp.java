// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.nio.charset.StandardCharsets;
import org.apache.velocity.VelocityContext;
import org.apache.velocity.app.VelocityEngine;

// JPB omits the helpmojo generator, but carries its original Velocity template.
class GeneratePluginHelp {
    public static void main(String[] args) throws Exception {
        var context = new VelocityContext();
        context.put("helpPackageName", "org.apache.maven.plugins.antrun");
        context.put("artifactId", "maven-antrun-plugin");
        context.put("goalPrefix", "antrun");
        context.put("useAnnotations", true);
        context.put("pluginHelpPath", "org.apache.maven.plugins/maven-antrun-plugin/plugin-help.xml");
        var engine = new VelocityEngine();
        engine.init();
        try (var template = new InputStreamReader(
                     GeneratePluginHelp.class.getResourceAsStream("/help-class-source.vm"),
                     StandardCharsets.UTF_8);
             var source = new OutputStreamWriter(System.out, StandardCharsets.UTF_8)) {
            if (!engine.evaluate(context, source, "HelpMojo", template)) {
                throw new IllegalStateException("Cannot render the AntRun help mojo");
            }
        }
    }
}
