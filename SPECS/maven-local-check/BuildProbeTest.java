// SPDX-License-Identifier: MulanPSL-2.0
package org.openruyi.buildprobe;

import org.junit.Test;
import static org.junit.Assert.assertEquals;

public class BuildProbeTest {
    @Test
    public void readsPackagedResource() throws Exception {
        assertEquals("openRuyi Maven build", BuildProbe.readResource());
    }
}
