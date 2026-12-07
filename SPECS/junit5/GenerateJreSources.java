// SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
//
// SPDX-License-Identifier: MulanPSL-2.0

import gg.jte.ContentType;
import gg.jte.TemplateEngine;
import gg.jte.output.FileOutput;
import gg.jte.resolve.DirectoryCodeResolver;
import junitbuild.generator.model.JRE;
import org.yaml.snakeyaml.Yaml;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

final class GenerateJreSources {
    public static void main(String[] args) throws Exception {
        Path work = Path.of(args[0]);
        Path templates = Path.of("junit-jupiter-api/src/templates/resources/main");
        Path catalog = Path.of("gradle/base/code-generator-model/src/main/resources/jre.yaml");
        Path license = Path.of("gradle/config/spotless/eclipse-public-license-2.0.java");

        List<JRE> versions = new ArrayList<>();
        try (var input = Files.newBufferedReader(catalog)) {
            List<Map<String, Object>> entries = new Yaml().load(input);
            for (var entry : entries) {
                versions.add(new JRE((Integer) entry.get("version"), (String) entry.get("since")));
            }
        }

        String template = "org/junit/jupiter/api/condition/JRE.java.jte";
        Path target = work.resolve("org/junit/jupiter/api/condition/JRE.java");
        Files.createDirectories(target.getParent());
        var engine = TemplateEngine.create(new DirectoryCodeResolver(templates),
                work.resolve("templates"), ContentType.Plain, GenerateJreSources.class.getClassLoader());
        try (var output = new FileOutput(target)) {
            engine.render(template, Map.of("jres", versions,
                    "licenseHeader", Files.readString(license).stripTrailing() + "\n"), output);
        }
    }
}
