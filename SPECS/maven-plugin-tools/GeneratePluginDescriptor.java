/*
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */
import java.io.Reader;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Collections;

import org.apache.maven.model.io.xpp3.MavenXpp3Reader;
import org.apache.maven.plugin.descriptor.MojoDescriptor;
import org.apache.maven.plugin.descriptor.PluginDescriptor;
import org.apache.maven.project.MavenProject;
import org.apache.maven.project.artifact.ProjectArtifact;
import org.apache.maven.settings.Settings;
import org.apache.maven.tools.plugin.DefaultPluginToolsRequest;
import org.apache.maven.tools.plugin.extractor.MojoDescriptorExtractor;
import org.apache.maven.tools.plugin.extractor.annotations.JavaAnnotationsMojoDescriptorExtractor;
import org.apache.maven.tools.plugin.generator.PluginDescriptorFilesGenerator;
import org.apache.maven.tools.plugin.generator.PluginHelpGenerator;
import org.apache.maven.tools.plugin.generator.PluginXdocGenerator;
import org.codehaus.plexus.DefaultContainerConfiguration;
import org.codehaus.plexus.DefaultPlexusContainer;
import org.codehaus.plexus.PlexusConstants;
import org.codehaus.plexus.classworlds.ClassWorld;
import org.codehaus.plexus.velocity.VelocityComponent;

class GeneratePluginDescriptor {
    public static void main(String[] args) throws Exception {
        Path module = Path.of(args[0]).toAbsolutePath();
        MavenProject project;
        try (Reader pom = Files.newBufferedReader(module.resolve("pom.xml"))) {
            project = new MavenProject(new MavenXpp3Reader().read(pom));
        }

        Path target = module.resolve("target");
        Path classes = target.resolve("classes");
        project.setFile(module.resolve("pom.xml").toFile());
        project.setVersion(args[1]);
        project.setPackaging("maven-plugin");
        project.setArtifact(new ProjectArtifact(project));
        project.getBuild().setDirectory(target.toString());
        project.getBuild().setOutputDirectory(classes.toString());
        project.addCompileSourceRoot(module.resolve("src/main/java").toString());

        PluginDescriptor descriptor = new PluginDescriptor();
        descriptor.setGroupId(project.getGroupId());
        descriptor.setArtifactId(project.getArtifactId());
        descriptor.setVersion(project.getVersion());
        descriptor.setName(project.getName());
        descriptor.setDescription(project.getDescription());
        descriptor.setGoalPrefix("plugin");

        DefaultPluginToolsRequest request = new DefaultPluginToolsRequest(project, descriptor);
        request.setEncoding("UTF-8");
        request.setDependencies(Collections.emptySet());
        request.setSettings(new Settings());

        DefaultContainerConfiguration configuration = new DefaultContainerConfiguration();
        configuration.setClassWorld(new ClassWorld("plugin-tools", Thread.currentThread().getContextClassLoader()));
        configuration.setClassPathScanning(PlexusConstants.SCANNING_INDEX);
        configuration.setAutoWiring(true);
        DefaultPlexusContainer container = new DefaultPlexusContainer(configuration);
        try {
            MojoDescriptorExtractor extractor = container.lookup(
                    MojoDescriptorExtractor.class, JavaAnnotationsMojoDescriptorExtractor.NAME);
            for (MojoDescriptor mojo : extractor.execute(request)) {
                mojo.setPluginDescriptor(descriptor);
                descriptor.addMojo(mojo);
            }
            if (descriptor.getMojo("descriptor") == null || descriptor.getMojo("helpmojo") == null) {
                throw new IllegalStateException("The compiled plugin needs both descriptor and helpmojo");
            }
            new PluginDescriptorFilesGenerator().execute(classes.resolve("META-INF/maven").toFile(), request);

            Path check = Files.createDirectories(target.resolve("check"));
            new PluginHelpGenerator()
                    .setMavenProject(project)
                    .setHelpPackageName("org.apache.maven.plugin.plugin")
                    .setGoalPrefix(descriptor.getGoalPrefix())
                    .setVelocityComponent(container.lookup(VelocityComponent.class))
                    .execute(check.toFile());
            new PluginXdocGenerator(project).execute(check.toFile(), request);
        } finally {
            container.dispose();
        }
    }
}
