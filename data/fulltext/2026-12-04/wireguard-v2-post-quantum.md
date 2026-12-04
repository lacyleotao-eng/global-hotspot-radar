# Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

Jason A. Donenfeld <jason at zx2c4.com> Wed Dec 2 21:05:49 UTC 2026
https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html

If you've been following the Internet lately, I'm sure you've noticed the recent chatter about mathematical advances via AI that might impact cryptographic security. I wanted to email you all to let you know that the WireGuard Project is aware of this, and is actively charting a path forward.

Firstly, it seems this is as good of a time as any to mention that WireGuard has a 256-bit pre-shared key option. If you can actually pre-share a key over a secure offline means, the security of the WireGuard protocol comes down to breaking that 256-bit ChaCha20 key, which isn't going to happen, rather than any asymmetric primitive. If you can't pre-share a key like that, you can run a variety of PQ key exchanges ... through an established WireGuard tunnel, and then pop the result into the pre-shared key slot. I believe some VPN providers are already doing this.

Moving forward, I've already begun investigating updating the protocol for a WireGuard v2. This is not an invitation to "let's all design it in a mailing list thread". ... WireGuard is designed around "versioned crypto". ... When things are broken (well, hopefully before things are broken), we'll roll out new software.

I should be frank though - it is certainly challenging (though hopefully not impossible) to come up with something really elegant that preserves all the properties we know and love about WireGuard, using the current crop of PQ crypto primitives. ECC was really in an ergonomic sweet spot, which we'll have to move on from.

背景链接即 NSA 2026 年建议立即向后量子密码迁移的新闻稿。
