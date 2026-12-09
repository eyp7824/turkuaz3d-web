package tr.turkuaz.canlitv

import android.content.pm.ActivityInfo
import android.graphics.Color
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.WindowManager
import android.widget.FrameLayout
import android.widget.ProgressBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.media3.common.MediaItem
import androidx.media3.common.PlaybackException
import androidx.media3.common.Player
import androidx.media3.datasource.DefaultHttpDataSource
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.exoplayer.source.DefaultMediaSourceFactory
import androidx.media3.ui.PlayerView

class PlayerActivity : AppCompatActivity() {
    companion object { var playlist: List<Channel> = emptyList() }

    private var player: ExoPlayer? = null
    private lateinit var view: PlayerView
    private lateinit var info: TextView
    private lateinit var msg: TextView
    private lateinit var spin: ProgressBar
    private var pos = 0
    private var attempt = 0
    private val agents = listOf(
        "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36",
        "VLC/3.0.20 LibVLC/3.0.20",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
    )

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR
        WindowCompat.setDecorFitsSystemWindows(window, false)
        val root = FrameLayout(this).apply { setBackgroundColor(Color.BLACK) }
        view = PlayerView(this).apply { useController = true; controllerShowTimeoutMs = 3000; setShowNextButton(true); setShowPreviousButton(true) }
        info = TextView(this).apply {
            setTextColor(Color.WHITE); textSize = 18f; typeface = android.graphics.Typeface.DEFAULT_BOLD
            setPadding(48, 36, 48, 90); setShadowLayer(8f, 0f, 0f, Color.BLACK)
            background = android.graphics.drawable.GradientDrawable(android.graphics.drawable.GradientDrawable.Orientation.TOP_BOTTOM, intArrayOf(0xCC000000.toInt(), 0x00000000))
        }
        msg = TextView(this).apply { setTextColor(Color.WHITE); textSize = 15f; gravity = Gravity.CENTER; setPadding(60, 0, 60, 0) }
        spin = ProgressBar(this).apply { indeterminateTintList = android.content.res.ColorStateList.valueOf(0xFFFF3B4E.toInt()) }
        root.addView(view, FrameLayout.LayoutParams(-1, -1))
        root.addView(info, FrameLayout.LayoutParams(-1, -2, Gravity.TOP))
        root.addView(spin, FrameLayout.LayoutParams(-2, -2, Gravity.CENTER))
        root.addView(msg, FrameLayout.LayoutParams(-1, -2, Gravity.CENTER))
        setContentView(root)
        pos = intent.getIntExtra("pos", 0)
        // önceki / sonraki düğmeleri kanal değiştirsin
        view.findViewById<View>(androidx.media3.ui.R.id.exo_next)?.setOnClickListener { go(pos + 1) }
        view.findViewById<View>(androidx.media3.ui.R.id.exo_prev)?.setOnClickListener { go(pos - 1) }
        view.setControllerVisibilityListener(PlayerView.ControllerVisibilityListener { v -> info.visibility = v })
        val c = WindowInsetsControllerCompat(window, window.decorView)
        c.hide(WindowInsetsCompat.Type.systemBars())
        c.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
    }

    private fun go(i: Int) {
        if (playlist.isEmpty()) return
        pos = (i + playlist.size) % playlist.size
        attempt = 0
        play()
    }

    private fun play() {
        val ch = playlist.getOrNull(pos) ?: return
        info.text = "🔴 ${ch.name}   ·   ${pos + 1}/${playlist.size}"
        msg.text = ""; spin.visibility = View.VISIBLE
        val http = DefaultHttpDataSource.Factory()
            .setAllowCrossProtocolRedirects(true)
            .setConnectTimeoutMs(15000).setReadTimeoutMs(15000)
            .setUserAgent(if (attempt == 0) (ch.userAgent ?: agents[0]) else agents[attempt % agents.size])
        ch.referrer?.let { http.setDefaultRequestProperties(mapOf("Referer" to it)) }
        player?.release()
        val p = ExoPlayer.Builder(this).setMediaSourceFactory(DefaultMediaSourceFactory(http)).build()
        p.addListener(object : Player.Listener {
            override fun onPlaybackStateChanged(st: Int) {
                spin.visibility = if (st == Player.STATE_BUFFERING) View.VISIBLE else View.GONE
            }
            override fun onPlayerError(e: PlaybackException) {
                if (e.errorCode == PlaybackException.ERROR_CODE_BEHIND_LIVE_WINDOW) {
                    p.seekToDefaultPosition(); p.prepare(); return
                }
                if (attempt < 2) { attempt++; view.post { play() }; return }
                spin.visibility = View.GONE
                var c: Throwable? = e; var detay = e.errorCodeName
                while (c != null) {
                    if (c is androidx.media3.datasource.HttpDataSource.InvalidResponseCodeException) { detay += " · HTTP ${c.responseCode}"; break }
                    c = c.cause
                }
                msg.text = "Bu kanal şu an açılamadı.\n($detay)\nÖnceki/sonraki düğmesiyle başka kanala geçebilirsiniz."
            }
        })
        view.player = p
        p.setMediaItem(MediaItem.fromUri(ch.url))
        p.prepare(); p.playWhenReady = true
        player = p
    }

    override fun onStart() { super.onStart(); play() }
    override fun onStop() { super.onStop(); player?.release(); player = null; view.player = null }
}
