// SPDX-License-Identifier: MulanPSL-2.0

import org.apache.commons.text.StringEscapeUtils;

class EscapeXml {
    public static void main(String[] args) {
        String escaped = StringEscapeUtils.escapeXml11("<openRuyi>");
        if (!"&lt;openRuyi&gt;".equals(escaped)) {
            throw new AssertionError("Unexpected XML escape result: " + escaped);
        }
        System.out.println("Commons Text XML escape check OK");
    }
}
