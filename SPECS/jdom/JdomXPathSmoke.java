/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */
import java.io.StringReader;
import org.jdom.Document;
import org.jdom.input.SAXBuilder;
import org.jdom.xpath.XPath;

class JdomXPathSmoke {
    public static void main(String[] args) throws Exception {
        Document document = new SAXBuilder().build(new StringReader(
                "<data xmlns:e='urn:openruyi:test'><e:item key='ok'/></data>"));
        XPath query = XPath.newInstance("/data/e:item/@key");
        query.addNamespace("e", "urn:openruyi:test");
        if (!"ok".equals(query.valueOf(document))) {
            throw new AssertionError("JDOM namespace-aware XPath returned an unexpected value");
        }
    }
}
