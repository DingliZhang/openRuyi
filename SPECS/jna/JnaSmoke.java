// SPDX-License-Identifier: MulanPSL-2.0

import com.sun.jna.Library;
import com.sun.jna.Native;
import com.sun.jna.Platform;

class JnaSmoke {
    interface ProcessLibrary extends Library {
        int getpid();
    }

    public static void main(String[] args) {
        ProcessLibrary libc = Native.load(Platform.C_LIBRARY_NAME, ProcessLibrary.class);
        if (libc.getpid() != ProcessHandle.current().pid()) {
            throw new AssertionError("JNA libc getpid returned a different process identifier");
        }
        System.out.println("JNA native library check OK");
    }
}
