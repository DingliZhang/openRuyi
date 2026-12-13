// SPDX-License-Identifier: MulanPSL-2.0

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.platform.engine.discovery.DiscoverySelectors.selectClass;
import static org.junit.platform.launcher.EngineFilter.includeEngines;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.platform.launcher.core.LauncherDiscoveryRequestBuilder;
import org.junit.platform.launcher.core.LauncherFactory;
import org.junit.platform.launcher.listeners.SummaryGeneratingListener;
import org.junit.platform.suite.api.SelectClasses;
import org.junit.platform.suite.api.Suite;

class JupiterCheck {
    public static class JupiterCase {
        @ParameterizedTest
        @CsvSource({"20, 22", "40, 2"})
        void adds(int left, int right) {
            assertEquals(42, left + right);
        }
    }

    public static class VintageCase {
        @org.junit.Test
        public void adds() {
            org.junit.Assert.assertEquals(42, 20 + 22);
        }
    }

    @Suite
    @SelectClasses(JupiterCase.class)
    public static class PlatformSuite {
    }

    public static void main(String[] args) {
        var request = LauncherDiscoveryRequestBuilder.request()
                .selectors(selectClass(JupiterCase.class), selectClass(VintageCase.class))
                .build();
        var listener = new SummaryGeneratingListener();
        LauncherFactory.create().execute(request, listener);
        var summary = listener.getSummary();
        summary.printTo(new java.io.PrintWriter(System.out, true));
        if (summary.getTestsSucceededCount() != 3 || summary.getTestsFailedCount() != 0) {
            throw new AssertionError("Unexpected JUnit test result: " + summary.getFailures());
        }

        var suite = LauncherDiscoveryRequestBuilder.request()
                .selectors(selectClass(PlatformSuite.class))
                .filters(includeEngines("junit-platform-suite"))
                .build();
        var suiteListener = new SummaryGeneratingListener();
        LauncherFactory.create().execute(suite, suiteListener);
        var suiteSummary = suiteListener.getSummary();
        suiteSummary.printTo(new java.io.PrintWriter(System.out, true));
        if (suiteSummary.getTestsSucceededCount() != 2 || suiteSummary.getTotalFailureCount() != 0) {
            throw new AssertionError("Unexpected suite result: " + suiteSummary.getFailures());
        }
    }
}
