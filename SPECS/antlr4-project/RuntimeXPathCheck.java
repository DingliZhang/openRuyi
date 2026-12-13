/*
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */
import org.antlr.v4.runtime.CharStreams;
import org.antlr.v4.runtime.RuntimeMetaData;
import org.antlr.v4.runtime.Token;
import org.antlr.v4.runtime.tree.xpath.XPathLexer;

class RuntimeXPathCheck {
    public static void main(String[] args) {
        String version = RuntimeMetaData.getRuntimeVersion();
        if (!args[0].equals(version)) {
            throw new AssertionError("Unexpected ANTLR runtime version " + version);
        }

        XPathLexer lexer = new XPathLexer(CharStreams.fromString("//Abc/!item"));
        int[] expected = {
            XPathLexer.ANYWHERE, XPathLexer.TOKEN_REF, XPathLexer.ROOT,
            XPathLexer.BANG, XPathLexer.RULE_REF, Token.EOF
        };
        for (int type : expected) {
            Token token = lexer.nextToken();
            if (token.getType() != type) {
                throw new AssertionError("Unexpected XPath token " + token);
            }
        }
        System.out.println("ANTLR " + version + " lexes XPath");
    }
}
