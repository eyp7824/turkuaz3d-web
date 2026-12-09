package tr.turkuaz.canlitv

import java.io.Serializable

/** Bir yayın adresi ve onu açmak için gereken başlıklar. */
data class Src(val url: String, val userAgent: String? = null, val referrer: String? = null) : Serializable

data class Channel(
    val name: String,
    val url: String,
    val logo: String,
    val group: String,
    val referrer: String?,
    val userAgent: String?,
    val source: String,
    val tvgId: String = "",
    val alts: List<Src> = emptyList()
) : Serializable {
    val primary get() = Src(url, userAgent, referrer)
    val all get() = listOf(primary) + alts
}

object M3u {
    private val attr = Regex("""([\w-]+)="([^"]*)"""")

    fun parse(text: String, source: String): List<Channel> {
        val out = ArrayList<Channel>()
        var name = ""; var logo = ""; var group = ""; var id = ""
        var ref: String? = null; var ua: String? = null
        var have = false
        for (raw in text.lineSequence()) {
            val l = raw.trim()
            if (l.isEmpty()) continue
            when {
                l.startsWith("#EXTINF") -> {
                    have = true; ref = null; ua = null
                    val a = attr.findAll(l).associate { it.groupValues[1] to it.groupValues[2] }
                    logo = a["tvg-logo"] ?: ""
                    group = a["group-title"] ?: ""
                    id = a["tvg-id"] ?: ""
                    a["http-referrer"]?.let { ref = it }
                    a["http-user-agent"]?.let { ua = it }
                    name = l.substringAfterLast(',').trim().ifEmpty { a["tvg-name"] ?: "?" }
                }
                l.startsWith("#EXTVLCOPT:http-referrer=") -> ref = l.substringAfter("=")
                l.startsWith("#EXTVLCOPT:http-user-agent=") -> ua = l.substringAfter("=")
                l.startsWith("#") -> {}
                have && l.startsWith("http") -> {
                    have = false
                    // web sayfası/YouTube linkleri uygulama dışına atmasın diye alınmaz
                    if (!Regex("youtube\\.com|youtu\\.be|\\.html?(\\?|$)", RegexOption.IGNORE_CASE).containsMatchIn(l))
                        out.add(Channel(name, l, logo, group, ref, ua, source, id))
                }
            }
        }
        return out
    }
}
