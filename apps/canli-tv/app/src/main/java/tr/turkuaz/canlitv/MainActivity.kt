package tr.turkuaz.canlitv

import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.text.Editable
import android.text.TextWatcher
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.GridLayoutManager
import androidx.recyclerview.widget.RecyclerView
import kotlin.concurrent.thread

class MainActivity : AppCompatActivity() {
    private var all: List<Channel> = emptyList()
    private var shown: List<Channel> = emptyList()
    private lateinit var adapter: Adapter
    private lateinit var status: TextView
    private lateinit var tabRow: LinearLayout
    private var tab = "Türkiye"
    private var query = ""
    private var favOnly = false
    private var showDead = false
    private lateinit var dbgView: TextView
    private var raw: List<Channel> = emptyList()
    private var checking = ""
    private var checkJob = 0
    private val favs by lazy { getSharedPreferences("fav", MODE_PRIVATE) }

    private val ACCENT = 0xFFFF3B4E.toInt()
    private val CARD = 0xFF171C26.toInt()
    private val MUTED = 0xFF8A94A6.toInt()
    private val palette = intArrayOf(0xFFE63946.toInt(), 0xFF3A86FF.toInt(), 0xFF8338EC.toInt(), 0xFF06A77D.toInt(), 0xFFF77F00.toInt(), 0xFFEF476F.toInt(), 0xFF118AB2.toInt())

    private val groupTr = mapOf("News" to "Haber", "Sports" to "Spor", "Entertainment" to "Eğlence", "General" to "Genel",
        "Music" to "Müzik", "Movies" to "Film", "Kids" to "Çocuk", "Documentary" to "Belgesel", "Religious" to "Dini",
        "Culture" to "Kültür", "Education" to "Eğitim", "Lifestyle" to "Yaşam", "Series" to "Dizi", "Business" to "Ekonomi",
        "Weather" to "Hava", "Animation" to "Animasyon", "Comedy" to "Komedi", "Cooking" to "Mutfak", "Shop" to "Alışveriş",
        "Travel" to "Seyahat", "Outdoor" to "Doğa", "Science" to "Bilim", "Family" to "Aile", "Undefined" to "Canlı yayın", "Public" to "Kamu", "Legislative" to "Meclis", "Classic" to "Klasik", "Relax" to "Dinlence")
    private fun tr(g: String) = groupTr[g.trim()] ?: g.trim()
    private fun dp(i: Int) = (i * resources.displayMetrics.density).toInt()
    private fun round(color: Int, r: Int) = GradientDrawable().apply { cornerRadius = dp(r).toFloat(); setColor(color) }

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        window.statusBarColor = 0xFF1A0B14.toInt()
        val root = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }

        // degrade başlık
        val header = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL; setPadding(dp(18), dp(18), dp(18), dp(16))
            background = GradientDrawable(GradientDrawable.Orientation.TL_BR, intArrayOf(0xFF2B0F1C.toInt(), 0xFF0E1116.toInt()))
        }
        val titleRow = LinearLayout(this).apply { gravity = Gravity.CENTER_VERTICAL }
        val dot = View(this).apply { background = GradientDrawable().apply { shape = GradientDrawable.OVAL; setColor(ACCENT) } }
        titleRow.addView(dot, LinearLayout.LayoutParams(dp(12), dp(12)).apply { rightMargin = dp(10) })
        titleRow.addView(TextView(this).apply {
            setOnLongClickListener { refreshDbg(); dbgView.visibility = if (dbgView.visibility == View.GONE) View.VISIBLE else View.GONE; true }
            text = "Canlı TV"; textSize = 26f; setTextColor(Color.WHITE); typeface = Typeface.create("sans-serif-black", Typeface.NORMAL)
        })
        header.addView(titleRow)
        header.addView(TextView(this).apply { text = "Türk kanalları, haber ve daha fazlası — canlı"; setTextColor(MUTED); textSize = 13f; setPadding(0, dp(2), 0, dp(12)) })
        val search = EditText(this).apply {
            hint = "🔍  Kanal ara…"; setHintTextColor(MUTED); setTextColor(Color.WHITE); textSize = 15f
            background = round(0xFF1F2633.toInt(), 14)
            setPadding(dp(16), dp(12), dp(16), dp(12)); isSingleLine = true
            addTextChangedListener(object : TextWatcher {
                override fun afterTextChanged(e: Editable?) { query = e.toString(); filter() }
                override fun beforeTextChanged(a: CharSequence?, b: Int, c: Int, d: Int) {}
                override fun onTextChanged(a: CharSequence?, b: Int, c: Int, d: Int) {}
            })
        }
        header.addView(search, LinearLayout.LayoutParams(-1, -2))
        root.addView(header)

        tabRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; setPadding(dp(14), dp(10), dp(6), dp(4)) }
        root.addView(HorizontalScrollView(this).apply { isHorizontalScrollBarEnabled = false; addView(tabRow) })
        status = TextView(this).apply { setTextColor(MUTED); textSize = 12f; setPadding(dp(18), dp(4), dp(18), dp(6)); setOnClickListener { showDead = !showDead; filter() } }
        root.addView(status)

        adapter = Adapter()
        val span = if (resources.displayMetrics.widthPixels / resources.displayMetrics.density > 600) 4 else 2
        val rv = RecyclerView(this).apply {
            layoutManager = GridLayoutManager(this@MainActivity, span); this.adapter = this@MainActivity.adapter
            setPadding(dp(10), dp(2), dp(10), dp(12)); clipToPadding = false
        }
        root.addView(rv, LinearLayout.LayoutParams(-1, 0, 1f))
        dbgView = TextView(this).apply { setTextColor(0xFF9CFF9C.toInt()); textSize = 9f; setPadding(dp(10), dp(4), dp(10), dp(4)); setBackgroundColor(0xFF0A0D12.toInt()) }
        dbgView.visibility = View.GONE; dbgView.maxLines = 40
        root.addView(dbgView)
        setContentView(root)
        buildTabs(); load()
    }

    override fun onResume() { super.onResume(); refreshDbg() }
    private fun refreshDbg() { dbgView.text = Health.reasons(this, raw).joinToString("\n").ifEmpty { getSharedPreferences("dbg", MODE_PRIVATE).getString("log", "") } }

    private fun buildTabs() {
        tabRow.removeAllViews()
        for (n in Repo.tabs.keys.toList() + "★ Favoriler") {
            val sel = if (n.startsWith("★")) favOnly else (!favOnly && n == tab)
            tabRow.addView(TextView(this).apply {
                text = n; textSize = 14f; setTextColor(if (sel) Color.WHITE else 0xFFB4BDCC.toInt())
                typeface = if (sel) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
                setPadding(dp(16), dp(9), dp(16), dp(9))
                background = round(if (sel) ACCENT else 0xFF1F2633.toInt(), 20)
                setOnClickListener {
                    if (n.startsWith("★")) { favOnly = true; filter() } else { favOnly = false; tab = n; load() }
                    buildTabs()
                }
            }, LinearLayout.LayoutParams(-2, -2).apply { rightMargin = dp(8) })
        }
    }

    private fun load() {
        status.text = "Kanallar yükleniyor…"
        val t = tab
        val job = ++checkJob
        thread {
            val cached = Repo.cached(this, t)
            if (cached.isNotEmpty()) runOnUiThread { if (t == tab) { raw = cached; filter() } }
            val fresh = Repo.refresh(this, t)
            val list = if (fresh.isNotEmpty()) fresh else cached
            runOnUiThread { if (t == tab) { raw = list; filter() } }
            if (list.isNotEmpty() && list.size <= 1300) Health.run(this, list) { ph, d, n, good ->
                if (job == checkJob && (d % 4 == 0 || d == n)) runOnUiThread {
                    checking = (if (ph == 1) "ağ kontrolü" else "oynatma testi") + " $d/$n"
                    if (d == n) filter() else status.text = "Kanallar deneniyor: $checking · $good açılıyor"
                }
            }
            runOnUiThread { if (job == checkJob) { checking = ""; filter() } }
        }
    }

    private fun filter() {
        val q = query.trim().lowercase()
        val st = raw.associateWith { Health.status(this, it) }
        val dead = raw.count { st[it] == false }
        var base = raw.filter { showDead == (st[it] == false) || (!showDead && st[it] != false) }
        if (showDead) base = raw.filter { st[it] == false }
        if (favOnly) base = base.filter { favs.contains(it.url) }
        // çalıştığı doğrulananlar önde
        base = base.sortedWith(compareBy<Channel>({ if (st[it] == true) 0 else 1 }, { it.name.lowercase() }))
        all = raw
        shown = if (q.isEmpty()) base else base.filter { it.name.lowercase().contains(q) || it.group.lowercase().contains(q) }
        val ok = st.values.count { it == true }
        status.text = when {
            raw.isEmpty() -> "Liste yüklenemedi. İnternet bağlantınızı kontrol edin."
            favOnly && shown.isEmpty() -> "Henüz favori yok — kartlardaki ☆ simgesine dokunun."
            showDead -> "${shown.size} çalışmayan kanal gösteriliyor · gizlemek için dokunun"
            else -> "${shown.size} kanal · $ok doğrulandı" + (if (checking.isNotEmpty()) " · $checking" else "") +
                (if (dead > 0) " · $dead çalışmayan gizli (göster)" else "")
        }
        adapter.notifyDataSetChanged()
    }

    private fun open(pos: Int) {
        PlayerActivity.playlist = shown
        startActivity(Intent(this, PlayerActivity::class.java).putExtra("pos", pos))
    }

    inner class VH(v: View, val logo: ImageView, val letter: TextView, val name: TextView, val grp: TextView, val star: TextView) : RecyclerView.ViewHolder(v)

    inner class Adapter : RecyclerView.Adapter<VH>() {
        override fun onCreateViewHolder(p: ViewGroup, t: Int): VH {
            val card = LinearLayout(this@MainActivity).apply {
                orientation = LinearLayout.VERTICAL; background = round(CARD, 16)
                layoutParams = RecyclerView.LayoutParams(-1, -2).apply { setMargins(dp(5), dp(5), dp(5), dp(5)) }
                elevation = dp(2).toFloat()
            }
            val top = FrameLayout(this@MainActivity).apply { background = round(0xFF222B3A.toInt(), 16) }
            val logo = ImageView(this@MainActivity).apply { scaleType = ImageView.ScaleType.FIT_CENTER; setPadding(dp(22), dp(30), dp(22), dp(12)) }
            val letter = TextView(this@MainActivity).apply { gravity = Gravity.CENTER; setTextColor(Color.WHITE); textSize = 30f; typeface = Typeface.DEFAULT_BOLD }
            val live = TextView(this@MainActivity).apply {
                text = "● CANLI"; setTextColor(Color.WHITE); textSize = 10f; typeface = Typeface.DEFAULT_BOLD
                setPadding(dp(7), dp(3), dp(7), dp(3)); background = round(ACCENT, 8)
            }
            val star = TextView(this@MainActivity).apply { textSize = 22f; setPadding(dp(10), dp(4), dp(10), dp(4)) }
            top.addView(letter, FrameLayout.LayoutParams(-1, -1))
            top.addView(logo, FrameLayout.LayoutParams(-1, -1))
            top.addView(live, FrameLayout.LayoutParams(-2, -2, Gravity.TOP or Gravity.START).apply { setMargins(dp(8), dp(8), 0, 0) })
            top.addView(star, FrameLayout.LayoutParams(-2, -2, Gravity.TOP or Gravity.END))
            card.addView(top, LinearLayout.LayoutParams(-1, dp(98)))
            val name = TextView(this@MainActivity).apply { setTextColor(Color.WHITE); textSize = 14f; maxLines = 1; typeface = Typeface.DEFAULT_BOLD; ellipsize = android.text.TextUtils.TruncateAt.END }
            val grp = TextView(this@MainActivity).apply { setTextColor(MUTED); textSize = 11f; maxLines = 1 }
            val info = LinearLayout(this@MainActivity).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(12), dp(8), dp(12), dp(10)) }
            info.addView(name); info.addView(grp)
            card.addView(info)
            return VH(card, logo, letter, name, grp, star)
        }

        override fun getItemCount() = shown.size

        override fun onBindViewHolder(h: VH, i: Int) {
            val c = shown[i]
            h.name.text = c.name.replace(Regex("""\s*\(\d+p\)|\s*\[.*?]"""), "")
            h.grp.text = c.group.split(";").joinToString(" · ") { tr(it) }.ifEmpty { "Canlı yayın" }
            h.letter.text = c.name.firstOrNull { it.isLetterOrDigit() }?.uppercase() ?: "TV"
            h.letter.setTextColor(palette[Math.abs(c.name.hashCode()) % palette.size])
            Logos.load(c.logo, h.logo)
            fun paint() { val f = favs.contains(c.url); h.star.text = if (f) "★" else "☆"; h.star.setTextColor(if (f) 0xFFFFC107.toInt() else 0xFFAAB3C2.toInt()) }
            paint()
            h.star.setOnClickListener {
                if (favs.contains(c.url)) favs.edit().remove(c.url).apply() else favs.edit().putString(c.url, c.name).apply()
                paint(); if (favOnly) filter()
            }
            h.itemView.setOnClickListener { open(h.bindingAdapterPosition) }
        }
    }
}
