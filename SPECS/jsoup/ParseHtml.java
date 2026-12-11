/*
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;

class ParseHtml {
    public static void main(String[] args) {
        Document document = Jsoup.parse("<ul><li>first<li>second</ul>");
        if (!document.select("ul > li").eachText().equals(java.util.List.of("first", "second"))) {
            throw new AssertionError("HTML parser did not recover the implied list item end tags");
        }
    }
}
