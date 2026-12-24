/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 *
 * SPDX-License-Identifier: MulanPSL-2.0
 */

import java.io.File;

import aQute.bnd.osgi.Builder;
import aQute.bnd.osgi.Constants;
import aQute.bnd.osgi.Jar;

class BuildGogoBundle {
    public static void main(String[] args) throws Exception {
        try (Builder builder = new Builder()) {
            builder.setProperties(new File(args[0]), new File(".").getCanonicalFile());
            builder.setProperty(Constants.BUNDLE_VERSION, args[2]);
            for (int i = 3; i < args.length; i++) {
                builder.addClasspath(new File(args[i]));
            }

            Jar bundle = builder.build();
            builder.getWarnings().forEach(System.err::println);
            if (!builder.isOk()) {
                throw new IllegalStateException(builder.getErrors().toString());
            }
            bundle.write(new File(args[1]));
        }
    }
}
