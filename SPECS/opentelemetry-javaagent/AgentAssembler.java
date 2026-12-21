// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import io.opentelemetry.javaagent.tooling.muzzle.generation.MuzzleCodeGenerationPlugin;
import java.io.File;
import java.io.IOException;
import java.net.URL;
import java.net.URLClassLoader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.ArrayList;
import java.util.List;
import java.util.jar.JarEntry;
import java.util.jar.JarFile;
import java.util.stream.Collectors;
import net.bytebuddy.ByteBuddy;
import net.bytebuddy.description.type.TypeDescription;
import net.bytebuddy.dynamic.ClassFileLocator;
import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.commons.ClassRemapper;
import org.objectweb.asm.commons.Remapper;

/** Build the application API for compiling bridges, then isolate the agent as in baseJavaagentJar. */
public final class AgentAssembler extends Remapper {
    private static final String OTEL = "io/opentelemetry/";
    private static final String AGENT = OTEL + "javaagent/";
    private static final String SERVICES = "META-INF/services/";
    private final boolean application;
    private final Path destination;

    private AgentAssembler(boolean application) {
        super(org.objectweb.asm.Opcodes.ASM9);
        this.application = application;
        destination = Path.of(application ? System.getProperty("application.output", "out/application") : "out/distribution");
    }

    @Override
    public String map(String name) {
        if (application) {
            return name.startsWith(OTEL) ? "application/" + name : name;
        }
        if (name.startsWith("application/io/opentelemetry/") || name.startsWith("application/java/util/logging/")) {
            return name.substring("application/".length());
        }
        if (name.equals(AGENT + "bootstrap/internal/classloader/stub/ClassLoader")) {
            return "java/lang/ClassLoader";
        }
        if (name.equals("java/util/logging/Logger")) {
            return AGENT + "bootstrap/PatchLogger";
        }
        if (name.startsWith(OTEL + "instrumentation/") && !name.startsWith(OTEL + "instrumentation/resources/")) {
            return AGENT + "shaded/" + name.substring(OTEL.length());
        }
        if (name.startsWith(OTEL + "api/") || name.startsWith(OTEL + "common/")
                || name.startsWith(OTEL + "semconv/") || name.startsWith(OTEL + "context/")) {
            return AGENT + "shaded/" + name;
        }
        if (name.startsWith("org/slf4j/")) {
            return AGENT + "slf4j/" + name.substring("org/slf4j/".length());
        }
        return name;
    }

    @Override
    public Object mapValue(Object value) {
        if (value instanceof String) {
            String text = (String) value;
            // Muzzle stores field and method types as JVM descriptor strings.
            if ((text.startsWith("L") || text.startsWith("[")) && text.endsWith(";")
                    && text.contains("io/opentelemetry/")) {
                return mapDesc(text);
            }
            if (text.indexOf('/') >= 0) {
                return map(text);
            }
            return map(text.replace('.', '/')).replace('/', '.');
        }
        return super.mapValue(value);
    }

    private void write(String name, byte[] bytes) throws IOException {
        if (name.startsWith("META-INF/versions/") || name.equals("module-info.class")) {
            return;
        }
        if (name.startsWith(SERVICES) && !application) {
            String api = (String) mapValue(name.substring(SERVICES.length()));
            Path out = destination.resolve("inst/" + SERVICES + api);
            Files.createDirectories(out.getParent());
            for (String line : new String(bytes, StandardCharsets.UTF_8).split("\\R")) {
                String value = line.split("#", 2)[0].trim();
                if (!value.isEmpty()) {
                    Files.writeString(out, mapValue(value) + "\n", StandardOpenOption.CREATE, StandardOpenOption.APPEND);
                }
            }
            return;
        }
        if (!name.endsWith(".class")) {
            return;
        }
        ClassReader reader = new ClassReader(bytes);
        String type = reader.getClassName();
        boolean api = type.startsWith(OTEL + "api/") || type.startsWith(OTEL + "common/")
            || type.startsWith(OTEL + "context/")
            || type.startsWith(OTEL + "instrumentation/api/") || type.startsWith(OTEL + "instrumentation/annotations/");
        if (application && !api && !type.startsWith(OTEL + "extension/incubator/metrics/")) {
            return;
        }
        // The bootstrap module also defines MethodHandles.Lookup suppliers
        // in instrumentation packages. Injected helpers use their loader.
        boolean lookup = type.startsWith(AGENT + "instrumentation/") && type.endsWith("LookupSupplier");
        boolean boot = api || lookup || type.startsWith(AGENT + "bootstrap/") || type.startsWith(OTEL + "semconv/")
            || type.startsWith(AGENT + "OpenTelemetryAgent");
        ClassWriter writer = new ClassWriter(0);
        reader.accept(new ClassRemapper(writer, this), 0);
        String target = application || boot ? map(type) + ".class" : "inst/" + map(type) + ".classdata";
        Path out = destination.resolve(target);
        Files.createDirectories(out.getParent());
        Files.write(out, writer.toByteArray());
    }

    private void add(Path path) throws IOException {
        if (Files.isDirectory(path)) {
            try (var files = Files.walk(path)) {
                for (Path file : files.filter(Files::isRegularFile).sorted().collect(Collectors.toList())) {
                    write(path.relativize(file).toString(), Files.readAllBytes(file));
                }
            }
        } else {
            try (JarFile jar = new JarFile(path.toFile(), false, JarFile.OPEN_READ, Runtime.version())) {
                for (JarEntry entry : jar.versionedStream().filter(e -> !e.isDirectory()).collect(Collectors.toList())) {
                    try (var stream = jar.getInputStream(entry)) {
                        write(entry.getName(), stream.readAllBytes());
                    }
                }
            }
        }
    }

    // Use the upstream Byte Buddy build plugin to emit module matchers and helper metadata.
    private static void muzzle(Path classes) throws Exception {
        List<URL> urls = new ArrayList<>();
        List<File> classpath = new ArrayList<>();
        for (String path : System.getProperty("java.class.path").split(File.pathSeparator)) {
            classpath.add(new File(path));
            urls.add(Path.of(path).toUri().toURL());
        }
        try (URLClassLoader loader = new URLClassLoader(urls.toArray(URL[]::new));
             MuzzleCodeGenerationPlugin plugin = new MuzzleCodeGenerationPlugin(classpath.toArray(File[]::new))) {
            for (String name : Files.readAllLines(classes.resolve(SERVICES
                    + "io.opentelemetry.javaagent.extension.instrumentation.InstrumentationModule"))) {
                Class<?> type = Class.forName(name, false, loader);
                TypeDescription description = new TypeDescription.ForLoadedType(type);
                if (!plugin.matches(description)) {
                    throw new IllegalStateException("Unexpected module " + name);
                }
                plugin.apply(new ByteBuddy().redefine(type), description, ClassFileLocator.ForClassLoader.of(loader))
                      .make().saveIn(classes.toFile());
            }
        }
    }

    public static void main(String[] args) throws Exception {
        if (args[0].equals("muzzle")) {
            muzzle(Path.of(args[1]));
            return;
        }
        AgentAssembler assembler = new AgentAssembler(args[0].equals("application"));
        for (int i = 1; i < args.length; i++) {
            for (String file : args[i].split(File.pathSeparator)) {
                assembler.add(Path.of(file));
            }
        }
    }
}
