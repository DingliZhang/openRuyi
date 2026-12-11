// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import io.netty.buffer.ByteBuf;
import io.netty.buffer.Unpooled;
import io.netty.channel.Channel;
import io.netty.channel.epoll.Epoll;
import io.netty.channel.epoll.EpollEventLoopGroup;
import io.netty.channel.epoll.EpollServerSocketChannel;

import java.net.InetSocketAddress;

class NettyNativeProbe {
    public static void main(String[] args) throws Exception {
        Epoll.ensureAvailability();
        EpollEventLoopGroup loops = new EpollEventLoopGroup(1);
        Channel channel = new EpollServerSocketChannel();
        ByteBuf buffer = Unpooled.directBuffer(4);
        try {
            loops.register(channel).sync();
            channel.bind(new InetSocketAddress("127.0.0.1", 0)).sync();
            buffer.writeInt(42);
            if (!channel.isActive() || buffer.readInt() != 42) {
                throw new AssertionError("Netty epoll or byte buffer check failed");
            }
            System.out.println("Netty 4.2 epoll and direct buffer OK");
        } finally {
            buffer.release();
            channel.close().sync();
            loops.shutdownGracefully().sync();
        }
    }
}
