/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */

package org.apache.maven.doxia.siterenderer;

import java.io.File;
import java.io.InputStream;
import java.io.Reader;
import java.net.URL;
import java.net.URLClassLoader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Collections;
import java.util.Locale;
import java.util.jar.JarEntry;
import java.util.jar.JarOutputStream;

import org.apache.commons.collections.ExtendedProperties;
import org.apache.maven.artifact.Artifact;
import org.apache.maven.artifact.DefaultArtifact;
import org.apache.maven.doxia.site.decoration.DecorationModel;
import org.apache.velocity.exception.ResourceNotFoundException;
import org.apache.velocity.util.ExtProperties;
import org.codehaus.plexus.PlexusTestCase;
import org.codehaus.plexus.util.IOUtil;

public class SiteTemplateTest extends PlexusTestCase
{
    public void testDefaultTemplateRendersXdoc() throws Exception
    {
        Path directory = Files.createTempDirectory( "doxia-default-template" );
        Artifact skin = createSkin( directory, null );
        DecorationModel decoration = new DecorationModel();
        decoration.setName( "Example documentation" );
        Renderer renderer = lookup( Renderer.class );
        SiteRenderingContext context = renderer.createContextForSkin(
            skin, Collections.emptyMap(), decoration, "Window title", Locale.ENGLISH );
        assertTrue( context.isUsingDefaultTemplate() );
        String html = renderXdoc( renderer, context, directory );
        assertTrue( html, html.contains( "<html" ) );
        assertTrue( html, html.contains( "Example documentation" ) );
        assertTrue( html, html.contains( "Body &amp; details" ) );
    }

    public void testSkinUsesVelocityToolsAndSiteLayout() throws Exception
    {
        Path directory = Files.createTempDirectory( "doxia-skin-template" );
        Artifact skin = createSkin( directory, "<html><head><title>$title</title></head>"
            + "<body id=\"skin\"><p>$math.add(2, 3)</p>$bodyContent</body></html>" );
        Renderer renderer = lookup( Renderer.class );
        SiteRenderingContext context = renderer.createContextForSkin(
            skin, Collections.emptyMap(), new DecorationModel(), "Window title", Locale.ENGLISH );
        assertFalse( context.isUsingDefaultTemplate() );
        String html = renderXdoc( renderer, context, directory );
        assertTrue( html, html.contains( "<body id=\"skin\"><p>5</p>" ) );
        assertTrue( html, html.contains( "Body &amp; details" ) );
        assertEquals( "UTF-8", context.getSkinModel().getEncoding() );
    }

    public void testSkinLoaderPreservesTheStreamApi() throws Exception
    {
        Path directory = Files.createTempDirectory( "doxia-loader" );
        Path template = directory.resolve( "test.vm" );
        Files.write( template, "café\r\nbody\r".getBytes( StandardCharsets.UTF_8 ) );
        Thread thread = Thread.currentThread();
        ClassLoader previous = thread.getContextClassLoader();

        try ( URLClassLoader loader = new URLClassLoader( new URL[]{ directory.toUri().toURL() }, previous ) )
        {
            thread.setContextClassLoader( loader );
            SkinResourceLoader resourceLoader = new SkinResourceLoader();
            resourceLoader.init( new ExtendedProperties() );
            resourceLoader.init( new ExtProperties() );

            String expected = "café" + System.lineSeparator() + "body" + System.lineSeparator();
            try ( InputStream stream = resourceLoader.getResourceStream( "/test.vm" ) )
            {
                assertEquals( expected, IOUtil.toString( stream, "UTF-8" ) );
            }
            try ( Reader reader = resourceLoader.getResourceReader( "/test.vm", "UTF-8" ) )
            {
                assertEquals( expected, IOUtil.toString( reader ) );
            }

            assertNull( resourceLoader.getResourceStream( "missing.vm" ) );
            try
            {
                resourceLoader.getResourceReader( "missing.vm", "UTF-8" );
                fail( "Expected Velocity to distinguish a missing resource" );
            }
            catch ( ResourceNotFoundException expectedException )
            {
                assertTrue( expectedException.getMessage().contains( "missing.vm" ) );
            }
        }
        finally
        {
            thread.setContextClassLoader( previous );
        }
    }

    private Artifact createSkin( Path directory, String template ) throws Exception
    {
        File skinFile = directory.resolve( "skin.jar" ).toFile();
        try ( JarOutputStream skin = new JarOutputStream( Files.newOutputStream( skinFile.toPath() ) ) )
        {
            if ( template != null )
            {
                writeEntry( skin, "META-INF/maven/site.vm", template );
            }
            writeEntry( skin, "META-INF/maven/skin.xml", "<skin><encoding>UTF-8</encoding></skin>" );
            writeEntry( skin, "css/theme.css", "body { color: black }" );
        }
        Artifact skin = new DefaultArtifact( "example", "skin", "1.0", null, "jar", "", null );
        skin.setFile( skinFile );
        return skin;
    }

    private String renderXdoc( Renderer renderer, SiteRenderingContext context, Path directory ) throws Exception
    {
        Path site = directory.resolve( "site" );
        Path xdoc = Files.createDirectories( site.resolve( "xdoc" ) );
        Files.write( xdoc.resolve( "index.xml" ), ( "<document><properties><title>Article</title></properties>"
            + "<body><section name=\"Details\"><p>Body &amp; details</p></section></body></document>" )
            .getBytes( StandardCharsets.UTF_8 ) );
        context.addSiteDirectory( site.toFile() );
        context.setRootDirectory( directory.toFile() );

        Path output = directory.resolve( "output" );
        renderer.render( renderer.locateDocumentFiles( context, true ).values(), context, output.toFile() );
        renderer.copyResources( context, output.toFile() );
        assertTrue( Files.exists( output.resolve( "css/theme.css" ) ) );
        return new String( Files.readAllBytes( output.resolve( "index.html" ) ), StandardCharsets.UTF_8 );
    }

    private void writeEntry( JarOutputStream jar, String path, String content ) throws Exception
    {
        jar.putNextEntry( new JarEntry( path ) );
        jar.write( content.getBytes( StandardCharsets.UTF_8 ) );
        jar.closeEntry();
    }
}
