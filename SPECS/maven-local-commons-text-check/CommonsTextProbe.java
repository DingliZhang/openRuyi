// SPDX-License-Identifier: MulanPSL-2.0
package org.openruyi.buildprobe;

import org.apache.commons.text.StringEscapeUtils;
import org.apache.commons.text.similarity.LevenshteinDistance;

public final class CommonsTextProbe {
    public static void main(String[] args) {
        String escaped = StringEscapeUtils.escapeXml11("<openRuyi>");
        int distance = LevenshteinDistance.getDefaultInstance().apply("kitten", "sitting");
        if (!"&lt;openRuyi&gt;".equals(escaped) || distance != 3) {
            throw new AssertionError("Unexpected Commons Text result: " + escaped + ", " + distance);
        }
        System.out.println("Commons Text consumer OK");
    }
}
