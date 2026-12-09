package tr.turkuaz.canlitv

import java.net.HttpURLConnection
import java.net.URL

object Http {
    const val UA = "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36"

    /** Yönlendirmeleri (http<->https dahil) izleyerek en çok [max] bayt okur. Son adresi de döner. */
    fun get(url: String, ua: String?, ref: String?, max: Int, timeout: Int = 6000, range: Boolean = false): Pair<String, ByteArray> {
        var u = url
        repeat(6) {
            val c = URL(u).openConnection() as HttpURLConnection
            c.instanceFollowRedirects = false
            c.connectTimeout = timeout; c.readTimeout = timeout
            c.setRequestProperty("User-Agent", ua ?: UA)
            c.setRequestProperty("Accept", "*/*")
            c.setRequestProperty("Accept-Encoding", "identity")
            ref?.let { c.setRequestProperty("Referer", it) }
            if (range) c.setRequestProperty("Range", "bytes=0-${max - 1}")
            try {
                val code = c.responseCode
                if (code in 300..399) {
                    val loc = c.getHeaderField("Location") ?: throw java.io.IOException("redirect")
                    u = URL(URL(u), loc).toString(); return@repeat
                }
                if (code !in 200..299) throw java.io.IOException("HTTP $code")
                val buf = java.io.ByteArrayOutputStream()
                c.inputStream.use { s ->
                    val b = ByteArray(8192)
                    while (buf.size() < max) { val n = s.read(b); if (n < 0) break; buf.write(b, 0, n) }
                }
                return u to buf.toByteArray()
            } finally { c.disconnect() }
        }
        throw java.io.IOException("çok fazla yönlendirme")
    }
}
