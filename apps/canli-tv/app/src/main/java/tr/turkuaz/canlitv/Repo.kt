package tr.turkuaz.canlitv

import android.content.Context
import org.json.JSONArray
import java.io.File

/** Kanal listesi kaynakları: iptv-org açık oynatma listeleri + aynı kanalın yedek adresleri. */
object Repo {
    const val BASE = "https://iptv-org.github.io/iptv/"
    val tabs = linkedMapOf(
        "Türkiye" to listOf("countries/tr.m3u"),
        "Haber" to listOf("categories/news.m3u"),
        "Azerbaycan/KKTC" to listOf("countries/az.m3u", "countries/cy.m3u"),
        "Tümü" to listOf("index.m3u")
    )

    /** Elle eklenen ek adaylar (kanal kimliği -> adresler). Çalışmıyorsa sağlık kontrolü eler. */
    private val extra = mapOf(
        "CNNTurk.tr" to listOf(
            Src("https://live.duhnet.tv//S2/HLS_LIVE/cnnturknp/playlist.m3u8", null, "https://www.cnnturk.com/"),
            Src("https://live.duhnet.tv/S2/HLS_LIVE/cnnturknp/playlist.m3u8", null, "https://www.cnnturk.com/"),
            Src("https://live.duhnet.tv/S2/HLS_LIVE/cnnturk/playlist.m3u8", null, "https://www.cnnturk.com/")
        )
    )

    /** Yayını yalnızca resmî sayfasındaki oynatıcıyla açılan kanallar (kanal kimliği -> sayfa). */
    val webPages = mapOf("CNNTurk.tr" to "https://www.cnnturk.com/canli-yayin")

    private fun key(f: String) = "pl_" + f.replace('/', '_')

    private fun fileText(ctx: Context, f: String): String? {
        val cache = ctx.getFileStreamPath(key(f))
        return if (cache.exists()) cache.readText() else if (f == "countries/tr.m3u")
            try { ctx.assets.open("tr.m3u").bufferedReader().readText() } catch (e: Exception) { null } else null
    }

    /** Ağa gitmeden: önbellek veya APK içindeki yedek liste. Anında döner. */
    fun cached(ctx: Context, tab: String): List<Channel> = build(ctx, tab) { fileText(ctx, it) }

    /** Ağdan taze liste. Başarısız olursa boş döner. */
    fun refresh(ctx: Context, tab: String): List<Channel> {
        val files = tabs[tab] ?: return emptyList()
        val pool = java.util.concurrent.Executors.newFixedThreadPool(files.size.coerceAtLeast(1))
        val fut = files.associateWith { f -> pool.submit<String?> {
            try { Http.get(BASE + f, null, null, 30_000_000, 20000).second.toString(Charsets.UTF_8)
                .also { ctx.openFileOutput(key(f), 0).use { o -> o.write(it.toByteArray()) } } } catch (e: Exception) { null } } }
        val texts = fut.mapValues { it.value.get() }
        pool.shutdown()
        loadAlternates(ctx, force = true)
        return build(ctx, tab) { texts[it] ?: fileText(ctx, it) }
    }

    private var altMap: Map<String, List<Src>>? = null

    private fun loadAlternates(ctx: Context, force: Boolean): Map<String, List<Src>> {
        altMap?.let { if (!force) return it }
        val f = ctx.getFileStreamPath("streams.json")
        val stale = !f.exists() || System.currentTimeMillis() - f.lastModified() > 24 * 3600_000L
        if (force && stale) try {
            val b = Http.get("https://iptv-org.github.io/api/streams.json", null, null, 30_000_000, 25000).second
            ctx.openFileOutput("streams.json", 0).use { it.write(b) }
        } catch (e: Exception) {}
        val m = HashMap<String, MutableList<Src>>()
        try {
            if (f.exists()) {
                val a = JSONArray(f.readText())
                for (i in 0 until a.length()) {
                    val o = a.getJSONObject(i)
                    val ch = o.optString("channel", "")
                    val url = o.optString("url", "")
                    if (ch.isEmpty() || url.isEmpty()) continue
                    m.getOrPut(ch) { ArrayList() }.add(Src(url, o.optString("user_agent", "").ifEmpty { null }, o.optString("referrer", "").ifEmpty { null }))
                }
            }
        } catch (e: Exception) {}
        for ((k, v) in extra) m.getOrPut(k) { ArrayList() }.addAll(v)
        altMap = m
        return m
    }

    private fun build(ctx: Context, tab: String, text: (String) -> String?): List<Channel> {
        val files = tabs[tab] ?: return emptyList()
        val alts = loadAlternates(ctx, false)
        val all = ArrayList<Channel>()
        for (f in files) text(f)?.let { all += M3u.parse(it, f) }
        return all.distinctBy { it.url }.map { c ->
            val id = c.tvgId.substringBefore("@")
            val others = alts[id].orEmpty().filter { it.url != c.url }.distinctBy { it.url }
            val ex = extra[id]
            if (ex != null) {
                // resmî adres ana adres olur; eski ana adres yedeğe düşer
                val f = ex.first()
                c.copy(url = f.url, referrer = f.referrer, userAgent = f.userAgent,
                    alts = (ex.drop(1) + c.primary + others).distinctBy { it.url }.filter { it.url != f.url })
            } else if (others.isEmpty()) c else c.copy(alts = others)
        }.sortedBy { it.name.lowercase() }
    }
}
