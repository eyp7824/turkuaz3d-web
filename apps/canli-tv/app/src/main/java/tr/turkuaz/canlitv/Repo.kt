package tr.turkuaz.canlitv

import android.content.Context
import java.net.HttpURLConnection
import java.net.URL

/** Kanal listesi kaynakları: iptv-org açık oynatma listeleri. */
object Repo {
    const val BASE = "https://iptv-org.github.io/iptv/"
    // sekme adı -> oynatma listesi
    val tabs = linkedMapOf(
        "Türkiye" to listOf("countries/tr.m3u"),
        "Haber" to listOf("categories/news.m3u"),
        "Azerbaycan/KKTC" to listOf("countries/az.m3u", "countries/cy.m3u"),
        "Tümü" to listOf("index.m3u")
    )

    fun download(u: String): String {
        val c = URL(u).openConnection() as HttpURLConnection
        c.connectTimeout = 15000; c.readTimeout = 30000
        c.setRequestProperty("User-Agent", "Mozilla/5.0 CanliTV")
        return c.inputStream.bufferedReader().use { it.readText() }
    }

    /** İnternetten indir, olmazsa önbellek, o da yoksa APK içindeki yedek liste. */
    fun load(ctx: Context, tab: String): List<Channel> {
        val files = tabs[tab] ?: return emptyList()
        val all = ArrayList<Channel>()
        for (f in files) {
            val key = "pl_" + f.replace('/', '_')
            val cache = ctx.getFileStreamPath(key)
            var text: String? = try {
                download(BASE + f).also { ctx.openFileOutput(key, 0).use { o -> o.write(it.toByteArray()) } }
            } catch (e: Exception) { null }
            if (text == null && cache.exists()) text = cache.readText()
            if (text == null) text = try {
                ctx.assets.open("tr.m3u").bufferedReader().readText().takeIf { f == "countries/tr.m3u" }
            } catch (e: Exception) { null }
            if (text != null) all += M3u.parse(text, f)
        }
        return all.distinctBy { it.url }.sortedBy { it.name.lowercase() }
    }
}
