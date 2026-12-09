package tr.turkuaz.canlitv

import android.content.Context
import java.net.URL
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicInteger

/** Kanalları telefonda gerçekten dener: liste -> (alt liste) -> ilk video parçası. */
object Health {
    private const val OK_TTL = 3 * 3600_000L
    private const val DEAD_TTL = 30 * 60_000L

    private fun prefs(c: Context) = c.getSharedPreferences("health", Context.MODE_PRIVATE)

    /** Kanal için bilinen sonuç: null=bilinmiyor, true=çalışıyor, false=çalışmıyor */
    fun status(c: Context, ch: Channel): Boolean? {
        val v = prefs(c).getString(ch.url, null) ?: return null
        val p = v.split("|")
        val age = System.currentTimeMillis() - (p[0].toLongOrNull() ?: 0)
        return when {
            p.getOrNull(1) == "ok" && age < OK_TTL -> true
            p.getOrNull(1) == "dead" && age < DEAD_TTL -> false
            else -> null
        }
    }

    /** Çalıştığı doğrulanan ilk adres (yoksa asıl adres) */
    fun best(c: Context, ch: Channel): Src {
        val v = prefs(c).getString(ch.url, null)?.split("|")
        val w = v?.getOrNull(2)
        return ch.all.firstOrNull { it.url == w } ?: ch.primary
    }

    fun probe(s: Src): Boolean = try {
        var (base, b) = Http.get(s.url, s.userAgent, s.referrer, 120_000)
        var t = String(b, Charsets.ISO_8859_1)
        if (!t.contains("#EXTM3U")) false else {
            fun first(txt: String) = txt.lineSequence().map { it.trim() }.firstOrNull { it.isNotEmpty() && !it.startsWith("#") }
            if (t.contains("#EXT-X-STREAM-INF")) {
                val v = first(t) ?: throw java.io.IOException("variant yok")
                val r = Http.get(URL(URL(base), v).toString(), s.userAgent, s.referrer, 120_000)
                base = r.first; t = String(r.second, Charsets.ISO_8859_1)
                if (!t.contains("#EXTM3U")) throw java.io.IOException("variant bozuk")
            }
            val seg = first(t) ?: throw java.io.IOException("parça yok")
            val d = Http.get(URL(URL(base), seg).toString(), s.userAgent, s.referrer, 1500, range = true).second
            d.size >= 188
        }
    } catch (e: Exception) { false }

    /** Tüm kanalları paralel dener. [progress] (yapılan, çalışan) ile sık sık çağrılır. */
    fun run(c: Context, list: List<Channel>, progress: (Int, Int, Int) -> Unit) {
        val todo = list.filter { status(c, it) == null }
        val done = AtomicInteger(); val good = AtomicInteger(list.size - todo.size - 0)
        good.set(list.count { status(c, it) == true })
        val pool = Executors.newFixedThreadPool(24)
        val p = prefs(c)
        for (ch in todo) pool.execute {
            var okSrc: Src? = null
            for (s in ch.all) { if (probe(s)) { okSrc = s; break } }
            val now = System.currentTimeMillis()
            synchronized(p) { p.edit().putString(ch.url, if (okSrc != null) "$now|ok|${okSrc.url}" else "$now|dead").apply() }
            if (okSrc != null) good.incrementAndGet()
            progress(done.incrementAndGet(), todo.size, good.get())
        }
        pool.shutdown()
        pool.awaitTermination(10, TimeUnit.MINUTES)
    }
}
