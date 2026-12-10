/*
 * Licensed to the Apache Software Foundation (ASF) under one
 * or more contributor license agreements.  See the NOTICE file
 * distributed with this work for additional information
 * regarding copyright ownership.  The ASF licenses this file
 * to you under the Apache License, Version 2.0 (the
 * "License"); you may not use this file except in compliance
 * with the License.  You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing,
 * software distributed under the License is distributed on an
 * "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 * KIND, either express or implied.  See the License for the
 * specific language governing permissions and limitations
 * under the License.
 */

package org.apache.parquet.column.values.bloomfilter;

import java.nio.ByteBuffer;

/**
 * The implementation of HashFunction interface. The XxHash uses XXH64 version xxHash
 * with a seed of 0.
 */
public class XxHash implements HashFunction {
  @Override
  public long hashBytes(byte[] input) {
    return xxh64(input);
  }

  @Override
  public long hashByteBuffer(ByteBuffer input) {
    ByteBuffer copy = input.duplicate();
    byte[] bytes = new byte[copy.remaining()];
    copy.get(bytes);
    return xxh64(bytes);
  }
  private static final long P1 = 0x9E3779B185EBCA87L;
  private static final long P2 = 0xC2B2AE3D27D4EB4FL;
  private static final long P3 = 0x165667B19E3779F9L;
  private static final long P4 = 0x85EBCA77C2B2AE63L;
  private static final long P5 = 0x27D4EB2F165667C5L;

  private static long round(long acc, long input) {
    acc += input * P2;
    acc = Long.rotateLeft(acc, 31);
    return acc * P1;
  }

  private static long merge(long hash, long value) {
    value = round(0, value);
    hash ^= value;
    return hash * P1 + P4;
  }

  private static long lane(byte[] bytes, int pos) {
    long result = 0;
    for (int i = 0; i < 8; i++) {
      result |= (bytes[pos + i] & 255L) << (8 * i);
    }
    return result;
  }

  private static int lane32(byte[] bytes, int pos) {
    return (bytes[pos] & 255)
        | ((bytes[pos + 1] & 255) << 8)
        | ((bytes[pos + 2] & 255) << 16)
        | ((bytes[pos + 3] & 255) << 24);
  }

  private static long xxh64(byte[] bytes) {
    int pos = 0;
    int end = bytes.length;
    long hash;
    if (end >= 32) {
      long v1 = P1 + P2;
      long v2 = P2;
      long v3 = 0;
      long v4 = -P1;
      int limit = end - 32;
      do {
        v1 = round(v1, lane(bytes, pos));
        v2 = round(v2, lane(bytes, pos + 8));
        v3 = round(v3, lane(bytes, pos + 16));
        v4 = round(v4, lane(bytes, pos + 24));
        pos += 32;
      } while (pos <= limit);
      hash = Long.rotateLeft(v1, 1) + Long.rotateLeft(v2, 7)
          + Long.rotateLeft(v3, 12) + Long.rotateLeft(v4, 18);
      hash = merge(hash, v1);
      hash = merge(hash, v2);
      hash = merge(hash, v3);
      hash = merge(hash, v4);
    } else {
      hash = P5;
    }
    hash += end;
    while (pos + 8 <= end) {
      long lane = round(0, lane(bytes, pos));
      hash ^= lane;
      hash = Long.rotateLeft(hash, 27) * P1 + P4;
      pos += 8;
    }
    if (pos + 4 <= end) {
      hash ^= (lane32(bytes, pos) & 0xffffffffL) * P1;
      hash = Long.rotateLeft(hash, 23) * P2 + P3;
      pos += 4;
    }
    while (pos < end) {
      hash ^= (bytes[pos] & 255L) * P5;
      hash = Long.rotateLeft(hash, 11) * P1;
      pos++;
    }
    hash ^= hash >>> 33;
    hash *= P2;
    hash ^= hash >>> 29;
    hash *= P3;
    hash ^= hash >>> 32;
    return hash;
  }

}
