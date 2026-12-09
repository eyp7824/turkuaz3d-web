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
import androidx.recyclerview.widget.LinearLayoutManager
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
    private val favs by lazy { getSharedPreferences("fav", MODE_PRIVATE) }

    private fun dp(i: Int) = (i * resources.displayMetrics.density).toInt()

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        val root = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(12), dp(12), dp(12), 0) }
        val title = TextView(this).apply {
            text = "📺 Canlı TV"; textSize = 22f; setTextColor(Color.WHITE); typeface = Typeface.DEFAULT_BOLD
        }
        val search = EditText(this).apply {
            hint = "Kanal ara…"; setHintTextColor(0xFF8892A0.toInt()); setTextColor(Color.WHITE)
            background = GradientDrawable().apply { cornerRadius = dp(10).toFloat(); setColor(0xFF1B212B.toInt()) }
            setPadding(dp(14), dp(10), dp(14), dp(10)); isSingleLine = true
            addTextChangedListener(object : TextWatcher {
                override fun afterTextChanged(e: Editable?) { query = e.toString(); filter() }
                override fun beforeTextChanged(a: CharSequence?, b: Int, c: Int, d: Int) {}
                override fun onTextChanged(a: CharSequence?, b: Int, c: Int, d: Int) {}
            })
        }
        tabRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val hs = HorizontalScrollView(this).apply { isHorizontalScrollBarEnabled = false; addView(tabRow) }
        status = TextView(this).apply { setTextColor(0xFF8892A0.toInt()); textSize = 12f; setPadding(0, dp(6), 0, dp(6)) }
        adapter = Adapter()
        val rv = RecyclerView(this).apply { layoutManager = LinearLayoutManager(this@MainActivity); this.adapter = this@MainActivity.adapter }
        root.addView(title)
        root.addView(search, lp(top = 10))
        root.addView(hs, lp(top = 8))
        root.addView(status)
        root.addView(rv, LinearLayout.LayoutParams(-1, 0, 1f))
        setContentView(root)
        buildTabs()
        load()
    }

    private fun lp(top: Int) = LinearLayout.LayoutParams(-1, -2).apply { topMargin = dp(top) }

    private fun buildTabs() {
        tabRow.removeAllViews()
        val names = Repo.tabs.keys.toList() + "★ Favoriler"
        for (n in names) {
            val sel = (n == tab && !favOnly) || (n.startsWith("★") && favOnly)
            tabRow.addView(TextView(this).apply {
                text = n; setTextColor(if (sel) Color.WHITE else 0xFFB0B8C4.toInt()); textSize = 14f
                setPadding(dp(14), dp(8), dp(14), dp(8))
                background = GradientDrawable().apply { cornerRadius = dp(18).toFloat(); setColor(if (sel) 0xFFE63946.toInt() else 0xFF1B212B.toInt()) }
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
        thread {
            val list = Repo.load(this, t)
            runOnUiThread { if (t == tab) { all = list; filter() } }
        }
    }

    private fun key(c: Channel) = c.url

    private fun filter() {
        val q = query.trim().lowercase()
        val base = if (favOnly) {
            Repo.tabs.keys.let { all }.filter { favs.contains(key(it)) }
        } else all
        shown = if (q.isEmpty()) base else base.filter { it.name.lowercase().contains(q) || it.group.lowercase().contains(q) }
        status.text = if (all.isEmpty() && !favOnly) "Liste yüklenemedi. İnternet bağlantınızı kontrol edin." else "${shown.size} kanal"
        adapter.notifyDataSetChanged()
    }

    private fun open(pos: Int) {
        PlayerActivity.playlist = shown
        startActivity(Intent(this, PlayerActivity::class.java).putExtra("pos", pos))
    }

    inner class VH(v: View, val logo: ImageView, val name: TextView, val grp: TextView, val star: TextView) : RecyclerView.ViewHolder(v)

    inner class Adapter : RecyclerView.Adapter<VH>() {
        override fun onCreateViewHolder(p: ViewGroup, t: Int): VH {
            val row = LinearLayout(this@MainActivity).apply {
                orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL
                setPadding(dp(10), dp(8), dp(10), dp(8))
                background = GradientDrawable().apply { cornerRadius = dp(10).toFloat(); setColor(0xFF161B22.toInt()) }
                layoutParams = RecyclerView.LayoutParams(-1, -2).apply { bottomMargin = dp(6) }
            }
            val logo = ImageView(this@MainActivity).apply { scaleType = ImageView.ScaleType.FIT_CENTER; setBackgroundColor(0xFF222A36.toInt()) }
            val col = LinearLayout(this@MainActivity).apply { orientation = LinearLayout.VERTICAL }
            val name = TextView(this@MainActivity).apply { setTextColor(Color.WHITE); textSize = 15f; maxLines = 1 }
            val grp = TextView(this@MainActivity).apply { setTextColor(0xFF8892A0.toInt()); textSize = 12f; maxLines = 1 }
            col.addView(name); col.addView(grp)
            val star = TextView(this@MainActivity).apply { textSize = 22f; setPadding(dp(10), 0, dp(4), 0) }
            row.addView(logo, LinearLayout.LayoutParams(dp(52), dp(40)))
            row.addView(col, LinearLayout.LayoutParams(0, -2, 1f).apply { leftMargin = dp(12) })
            row.addView(star)
            return VH(row, logo, name, grp, star)
        }

        override fun getItemCount() = shown.size

        override fun onBindViewHolder(h: VH, i: Int) {
            val c = shown[i]
            h.name.text = c.name
            h.grp.text = c.group
            Logos.load(c.logo, h.logo)
            fun paint() { val f = favs.contains(key(c)); h.star.text = if (f) "★" else "☆"; h.star.setTextColor(if (f) 0xFFFFC107.toInt() else 0xFF6B7584.toInt()) }
            paint()
            h.star.setOnClickListener {
                if (favs.contains(key(c))) favs.edit().remove(key(c)).apply() else favs.edit().putString(key(c), c.name).apply()
                paint(); if (favOnly) filter()
            }
            h.itemView.setOnClickListener { open(h.bindingAdapterPosition) }
        }
    }
}
