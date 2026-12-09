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

    private fun prefs(c: Context) = c.getSharedPreferences("health4", Context.MODE_PRIVATE)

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

    /** Çalıştığı doğrulanan adres (yoksa asıl adres) */
    fun best(c: Context, ch: Channel): Src {
        val v = prefs(c).getString(ch.url, null)?.split("|")
        val w = if (v?.getOrNull(1) == "ok") v.getOrNull(2) else null
        if (w == null) return ch.primary
        return ch.all.firstOrNull { it.url == w } ?: Src(w, ch.primary.userAgent, ch.primary.referrer)
    }

    /** Ana listede ayrı ses grubu vb. sorun çıkarsa doğrudan en iyi video listesini dener. */
    fun variantOf(s: Src): Src? = try {
        val (base, b) = Http.get(s.url, s.userAgent, s.referrer, 120_000)
        val lines = String(b, Charsets.ISO_8859_1).lines().map { it.trim() }
        var best: String? = null; var bw = -1L
        for (i in lines.indices) if (lines[i].startsWith("#EXT-X-STREAM-INF")) {
            val bwv = Regex("BANDWIDTH=(\\d+)").find(lines[i])?.groupValues?.get(1)?.toLongOrNull() ?: 0
            val u = lines.drop(i + 1).firstOrNull { it.isNotEmpty() && !it.startsWith("#") }
            if (u != null && bwv > bw) { bw = bwv; best = URL(URL(base), u).toString() }
        }
        best?.let { Src(it, s.userAgent, s.referrer) }
    } catch (e: Exception) { null }

    /** Sebebi bilinen çalışmayan kanallar (hata ayıklama için) */
    fun reasons(c: Context, list: List<Channel>): List<String> = list.mapNotNull { ch ->
        val p = prefs(c).getString(ch.url, null)?.split("|", limit = 3)
        if (p?.getOrNull(1) == "dead" && !p.getOrNull(2).isNullOrEmpty()) "${ch.name}: ${p[2]}" else null
    }

    /** Doğrulanan oynatma yöntemi (bilinmiyorsa 1) */
    fun mode(c: Context, ch: Channel): Int = prefs(c).getString(ch.url, null)?.split("|")?.getOrNull(3)?.toIntOrNull() ?: 1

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

    /** 1. aşama: hızlı ağ kontrolü (24 paralel). 2. aşama: yalnızca geçenler için gerçek ekransız oynatma (3 paralel).
     *  [progress] (aşama, yapılan, toplam, çalışan) */
    fun run(c: Context, list: List<Channel>, progress: (Int, Int, Int, Int) -> Unit) {
        val p = prefs(c)
        val todo = list.filter { status(c, it) == null }
        if (todo.isEmpty()) return
        // 1. aşama
        val netOk = java.util.Collections.synchronizedList(ArrayList<Pair<Channel, Src>>())
        val d1 = AtomicInteger()
        val pool = Executors.newFixedThreadPool(24)
        for (ch in todo) pool.execute {
            val s = ch.all.firstOrNull { probe(it) }
            if (s != null) netOk.add(ch to s)
            else synchronized(p) { p.edit().putString(ch.url, "${System.currentTimeMillis()}|dead").apply() }
            progress(1, d1.incrementAndGet(), todo.size, netOk.size)
        }
        pool.shutdown(); pool.awaitTermination(10, TimeUnit.MINUTES)
        // 2. aşama: gerçek oynatma
        val d2 = AtomicInteger(); val good = AtomicInteger(list.count { status(c, it) == true })
        val pool2 = Executors.newFixedThreadPool(3)
        for ((ch, first) in netOk.toList()) pool2.execute {
            var win: Pair<Src, Int>? = null
            var reason = ""
            val order = listOf(first) + ch.all.filter { it.url != first.url }
            loop@ for ((i, s) in order.withIndex()) {
                val modes = if (i == 0) intArrayOf(1, 2, 0, 3) else intArrayOf(1, 2)
                for (m in modes) {
                    val r = Probe.play(c, s, m)
                    if (r == null) { win = s to m; break@loop }
                    if (i == 0 && m == 1) reason = r
                }
            }
            if (win == null) {
                // ana liste olmadan doğrudan video listesi, sonra sessiz video
                val v = variantOf(first)
                val tries = ArrayList<Pair<Src, Int>>()
                tries += first to 5; tries += first to 6
                if (v != null) { tries += v to 1; tries += v to 5; tries += v to 6 }
                tries += first to 4
                for ((s2, m2) in tries) { if (Probe.play(c, s2, m2) == null) { win = s2 to m2; break } }
            }
            val now = System.currentTimeMillis()
            synchronized(p) { p.edit().putString(ch.url, if (win != null) "$now|ok|${win.first.url}|${win.second}" else "$now|dead|${reason.replace("|", "/")}").apply() }
            if (win != null) good.incrementAndGet()
            progress(2, d2.incrementAndGet(), netOk.size, good.get())
        }
        pool2.shutdown(); pool2.awaitTermination(40, TimeUnit.MINUTES)
    }
}
