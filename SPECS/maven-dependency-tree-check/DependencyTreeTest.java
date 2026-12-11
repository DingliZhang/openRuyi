/*
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */
package org.openruyi.check;

import java.util.Collections;
import org.apache.maven.artifact.Artifact;
import org.apache.maven.artifact.DefaultArtifact;
import org.apache.maven.artifact.handler.DefaultArtifactHandler;
import org.apache.maven.model.Model;
import org.apache.maven.project.DefaultProjectBuildingRequest;
import org.apache.maven.project.MavenProject;
import org.apache.maven.repository.internal.MavenRepositorySystemUtils;
import org.apache.maven.shared.dependency.graph.DependencyCollectorRequest;
import org.apache.maven.shared.dependency.graph.DependencyNode;
import org.apache.maven.shared.dependency.graph.internal.DefaultDependencyCollectorBuilder;
import org.eclipse.aether.DefaultRepositorySystemSession;
import org.eclipse.aether.RepositorySystem;
import org.eclipse.aether.repository.LocalRepository;
import org.junit.Rule;
import org.junit.Test;
import org.junit.rules.TemporaryFolder;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;

public class DependencyTreeTest {
    @Rule
    public TemporaryFolder temporaryDirectory = new TemporaryFolder();

    @Test
    public void collectsTheProjectRootOffline() throws Exception {
        RepositorySystem resolver = MavenRepositorySystemUtils.newServiceLocator()
                .getService(RepositorySystem.class);
        DefaultRepositorySystemSession session = MavenRepositorySystemUtils.newSession();
        session.setOffline(true);
        LocalRepository emptyRepository = new LocalRepository(temporaryDirectory.newFolder());
        session.setLocalRepositoryManager(resolver.newLocalRepositoryManager(session, emptyRepository));

        Model model = new Model();
        model.setGroupId("org.openruyi.check");
        model.setArtifactId("dependency-tree-fixture");
        model.setVersion("1.0");
        MavenProject project = new MavenProject(model);
        Artifact artifact = new DefaultArtifact(model.getGroupId(), model.getArtifactId(),
                model.getVersion(), Artifact.SCOPE_COMPILE, "jar", null, new DefaultArtifactHandler("jar"));
        project.setArtifact(artifact);
        project.setRemoteArtifactRepositories(Collections.emptyList());

        DefaultProjectBuildingRequest request = new DefaultProjectBuildingRequest();
        request.setRepositorySession(session);
        request.setProject(project);
        DependencyNode node = new DefaultDependencyCollectorBuilder(resolver)
                .collectDependencyGraph(new DependencyCollectorRequest(request));

        assertEquals("dependency-tree-fixture", node.getArtifact().getArtifactId());
        assertEquals("1.0", node.getArtifact().getVersion());
        assertTrue(node.getChildren().isEmpty());
    }
}
