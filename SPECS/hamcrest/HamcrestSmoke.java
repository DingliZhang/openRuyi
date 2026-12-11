// SPDX-License-Identifier: MulanPSL-2.0

import java.util.List;
import static org.hamcrest.MatcherAssert.assertThat;
import static org.hamcrest.Matchers.contains;
import static org.hamcrest.Matchers.equalTo;

class HamcrestSmoke {
    public static void main(String[] args) {
        assertThat(List.of("open", "Ruyi"), contains(equalTo("open"), equalTo("Ruyi")));
        System.out.println("Hamcrest matcher check OK");
    }
}
