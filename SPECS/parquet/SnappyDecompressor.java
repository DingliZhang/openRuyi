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
package org.apache.parquet.hadoop.codec;

import java.io.IOException;
import java.nio.ByteBuffer;

public class SnappyDecompressor extends NonBlockedDecompressor {

  private final io.airlift.compress.snappy.SnappyDecompressor snappy = new io.airlift.compress.snappy.SnappyDecompressor();

  @Override
  protected int uncompress(ByteBuffer compressed, ByteBuffer uncompressed) throws IOException {
    int before = uncompressed.position();
    snappy.decompress(compressed, uncompressed);
    int size = uncompressed.position() - before;
    uncompressed.position(before);
    return size;
  }

  @Override
  protected int maxUncompressedLength(ByteBuffer compressed, int maxUncompressedLength) throws IOException {
    ByteBuffer input = compressed.duplicate();
    long result = 0;
    int shift = 0;
    while (input.hasRemaining() && shift < 32) {
      int value = input.get() & 0xff;
      result |= (long) (value & 0x7f) << shift;
      if ((value & 0x80) == 0) {
        return (int) result;
      }
      shift += 7;
    }
    throw new IOException("Invalid Snappy uncompressed length header");
  }
} // class SnappyDecompressor
