// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

package junitbuild.generator.model;

import gg.jte.ContentType;
import gg.jte.TemplateEngine;
import gg.jte.output.FileOutput;
import gg.jte.resolve.DirectoryCodeResolver;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import org.yaml.snakeyaml.LoaderOptions;
import org.yaml.snakeyaml.Yaml;
import org.yaml.snakeyaml.constructor.SafeConstructor;

/** Inputs to JUnit's JRE.java.jte and a Maven build entry point for the Gradle generation task. */
public record JRE(int version, String since) {
    public int getVersion() {
        return version;
    }

    public String getSince() {
        return since;
    }

    public static void main(String[] args) throws Exception {
        var yaml = new Yaml(new SafeConstructor(new LoaderOptions()));
        List<Map<String, Object>> rows = yaml.load(Files.readString(
                Path.of("gradle/base/code-generator-model/src/main/resources/jre.yaml")));
        var jres = rows.stream()
                .map(row -> new JRE((Integer) row.get("version"), (String) row.get("since")))
                .toList();
        var header = Files.readString(Path.of("gradle/config/spotless/eclipse-public-license-2.0.java"));
        var source = Path.of("junit-jupiter-api/src");
        var resolver = new DirectoryCodeResolver(source.resolve("templates/resources/main"));
        var engine = TemplateEngine.create(resolver, Path.of("target/templates"), ContentType.Plain);
        var file = "org/junit/jupiter/api/condition/JRE.java";
        try (var output = new FileOutput(source.resolve("main/java").resolve(file))) {
            engine.render(file + ".jte", Map.of("allJres", jres, "minRuntimeVersion", 17,
                    "licenseHeader", header.stripTrailing() + "\n"), output);
        }
    }
}
