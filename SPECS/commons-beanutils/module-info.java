/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-License-Identifier: MulanPSL-2.0
 */

module org.apache.commons.beanutils {
    requires commons.collections;
    requires java.desktop;
    requires java.sql;
    requires commons.logging;

    exports org.apache.commons.beanutils;
    exports org.apache.commons.beanutils.converters;
    exports org.apache.commons.beanutils.expression;
    exports org.apache.commons.beanutils.locale;
    exports org.apache.commons.beanutils.locale.converters;
}
