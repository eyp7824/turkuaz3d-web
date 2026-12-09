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
import androidx.media3.exoplayer.DefaultLoadControl
import androidx.media3.exoplayer.DefaultRenderersFactory
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.exoplayer.analytics.AnalyticsListener
import androidx.media3.exoplayer.DecoderReuseEvaluation
import androidx.media3.common.Format
import androidx.media3.exoplayer.source.LoadEventInfo
import androidx.media3.exoplayer.source.MediaLoadData
import androidx.media3.exoplayer.hls.HlsMediaSource
import androidx.media3.exoplayer.source.DefaultMediaSourceFactory
import androidx.media3.exoplayer.source.MediaSource
import androidx.media3.exoplayer.trackselection.DefaultTrackSelector
import androidx.media3.exoplayer.upstream.DefaultBandwidthMeter
import androidx.media3.ui.PlayerView

class PlayerActivity : AppCompatActivity() {
    companion object { var playlist: List<Channel> = emptyList() }

    private class Try(val src: Src, val ua: String?, val mode: Int)

    private var player: ExoPlayer? = null
    private lateinit var view: PlayerView
    private lateinit var root: FrameLayout
    private var texture = false
    private var gotFrame = false
    private var token = 0
    private val handler = android.os.Handler(android.os.Looper.getMainLooper())
    private lateinit var info: TextView
    private lateinit var msg: TextView
    private lateinit var spin: ProgressBar
    private lateinit var dbg: TextView
    private val dbgLines = ArrayDeque<String>()
    private fun log(m: String) { runOnUiThread { dbgLines.addLast(m); while (dbgLines.size > 14) dbgLines.removeFirst(); dbg.text = dbgLines.takeLast(9).joinToString("\n"); getSharedPreferences("dbg", MODE_PRIVATE).edit().putString("log", (playlist.getOrNull(pos)?.name ?: "") + "\n" + dbgLines.joinToString("\n")).apply() } }
    private var pos = 0
    private var tries: List<Try> = emptyList()
    private var attempt = 0
    private var lastError = ""
    private val VLC = "VLC/3.0.20 LibVLC/3.0.20"

    override fun onCreate(s: Bundle?) {
        super.onCreate(s)
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        requestedOrientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR
        WindowCompat.setDecorFitsSystemWindows(window, false)
        root = FrameLayout(this).apply { setBackgroundColor(Color.BLACK) }
        view = inflateView(false)
        info = TextView(this).apply {
            setTextColor(Color.WHITE); textSize = 18f; typeface = android.graphics.Typeface.DEFAULT_BOLD
            setPadding(48, 36, 48, 90); setShadowLayer(8f, 0f, 0f, Color.BLACK)
            background = android.graphics.drawable.GradientDrawable(android.graphics.drawable.GradientDrawable.Orientation.TOP_BOTTOM, intArrayOf(0xCC000000.toInt(), 0x00000000))
        }
        msg = TextView(this).apply { setTextColor(Color.WHITE); textSize = 15f; gravity = Gravity.CENTER; setPadding(60, 0, 60, 0) }
        spin = ProgressBar(this).apply { indeterminateTintList = android.content.res.ColorStateList.valueOf(0xFFFF3B4E.toInt()) }
        root.addView(view, 0, FrameLayout.LayoutParams(-1, -1))
        root.addView(info, FrameLayout.LayoutParams(-1, -2, Gravity.TOP))
        dbg = TextView(this).apply { setTextColor(0xFF9CFF9C.toInt()); textSize = 10f; setPadding(24, 8, 24, 8); setBackgroundColor(0x88000000.toInt()) }
        root.addView(spin, FrameLayout.LayoutParams(-2, -2, Gravity.CENTER))
        root.addView(dbg, FrameLayout.LayoutParams(-1, -2, Gravity.BOTTOM or Gravity.START).apply { bottomMargin = 40 })
        root.addView(msg, FrameLayout.LayoutParams(-1, -2, Gravity.BOTTOM).apply { bottomMargin = 220 })
        setContentView(root)
        pos = intent.getIntExtra("pos", 0)
        val c = WindowInsetsControllerCompat(window, window.decorView)
        c.hide(WindowInsetsCompat.Type.systemBars())
        c.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
    }

    private fun inflateView(tex: Boolean): PlayerView {
        val v = layoutInflater.inflate(if (tex) R.layout.player_texture else R.layout.player_surface, null) as PlayerView
        v.useController = true; v.controllerShowTimeoutMs = 3000; v.setShowNextButton(true); v.setShowPreviousButton(true)
        v.findViewById<View>(androidx.media3.ui.R.id.exo_next)?.setOnClickListener { go(pos + 1) }
        v.findViewById<View>(androidx.media3.ui.R.id.exo_prev)?.setOnClickListener { go(pos - 1) }
        v.setControllerVisibilityListener(PlayerView.ControllerVisibilityListener { vis -> if (::info.isInitialized) info.visibility = vis })
        texture = tex
        return v
    }

    private fun ensureView(tex: Boolean) {
        if (tex == texture) return
        view.player = null
        root.removeView(view)
        view = inflateView(tex)
        root.addView(view, 0, FrameLayout.LayoutParams(-1, -1))
    }

    private fun go(i: Int) {
        if (playlist.isEmpty()) return
        pos = (i + playlist.size) % playlist.size
        start()
    }

    /** Sağlık kontrolünde çalışan adres önce; sonra yedekler; ilk adres için ayrıca VLC kimliği. */
    private fun start() {
        val ch = playlist.getOrNull(pos) ?: return
        info.text = "🔴 ${ch.name}   ·   ${pos + 1}/${playlist.size}"
        val best = Health.best(this, ch)
        val order = listOf(best) + ch.all.filter { it.url != best.url }
        val t = ArrayList<Try>()
        // aynı adres için 4 farklı oynatma yöntemi (kare gelmezse otomatik geçilir), sonra yedek adresler
        for (m in 0..3) t += Try(order[0], order[0].userAgent ?: Http.UA, m)
        for (sx in order.drop(1)) t += Try(sx, sx.userAgent ?: Http.UA, 1)
        t += Try(order[0], VLC, 1)
        tries = t.take(9); attempt = 0; lastError = ""
        play()
    }

    private fun play() {
        val tr = tries.getOrNull(attempt) ?: return
        msg.text = ""; spin.visibility = View.VISIBLE
        gotFrame = false
        val myToken = ++token
        log("yöntem=${tr.mode} (${listOf("HLS hızlı","HLS normal","Texture","Yazılım çözücü")[tr.mode]})")
        ensureView(tr.mode >= 2)
        val http = DefaultHttpDataSource.Factory()
            .setAllowCrossProtocolRedirects(true)
            .setConnectTimeoutMs(8000).setReadTimeoutMs(10000)
            .setUserAgent(tr.ua ?: Http.UA)
        tr.src.referrer?.let { http.setDefaultRequestProperties(mapOf("Referer" to it)) }
        player?.release()
        // Hızlı başlangıç + yüksek kalite: büyük başlangıç bant genişliği tahmini, küçük başlama tamponu
        val meter = DefaultBandwidthMeter.Builder(this).setInitialBitrateEstimate(12_000_000L).build()
        val load = DefaultLoadControl.Builder()
            .setBufferDurationsMs(20_000, 60_000, 1_200, 2_500)
            .setPrioritizeTimeOverSizeThresholds(true).build()
        val sel = DefaultTrackSelector(this).also {
            it.parameters = it.buildUponParameters().setAllowVideoMixedMimeTypeAdaptiveness(true).setForceHighestSupportedBitrate(false).build()
        }
        val rf = DefaultRenderersFactory(this).setEnableDecoderFallback(true)
        if (tr.mode == 3) rf.setMediaCodecSelector { mime, secure, tunneling ->
            androidx.media3.exoplayer.mediacodec.MediaCodecSelector.DEFAULT.getDecoderInfos(mime, secure, tunneling)
                .sortedBy { if (it.name.startsWith("c2.android") || it.name.startsWith("OMX.google")) 0 else 1 }
        }
        val p = ExoPlayer.Builder(this, rf)
            .setBandwidthMeter(meter).setLoadControl(load).setTrackSelector(sel)
            .setMediaSourceFactory(DefaultMediaSourceFactory(http)).build()
        p.addListener(object : Player.Listener {
            override fun onPlaybackStateChanged(st: Int) {
                spin.visibility = if (st == Player.STATE_BUFFERING) View.VISIBLE else View.GONE
            }
            override fun onPlayerError(e: PlaybackException) {
                if (e.errorCode == PlaybackException.ERROR_CODE_BEHIND_LIVE_WINDOW) {
                    p.seekToDefaultPosition(); p.prepare(); return
                }
                var c: Throwable? = e; var detay = e.errorCodeName
                while (c != null) {
                    if (c is androidx.media3.datasource.HttpDataSource.InvalidResponseCodeException) { detay += " · HTTP ${c.responseCode}"; break }
                    c = c.cause
                }
                lastError = detay; log("HATA $detay · ${e.cause?.javaClass?.simpleName} ${e.cause?.message?.take(80)}")
                if (attempt + 1 < tries.size) { attempt++; view.post { play() }; return }
                spin.visibility = View.GONE
                msg.text = "Bu kanal açılamadı.\n($detay)\nÖnceki/sonraki düğmesiyle başka kanala geçebilirsiniz."
            }
        })
        p.addAnalyticsListener(object : AnalyticsListener {
            override fun onPlaybackStateChanged(t: AnalyticsListener.EventTime, state: Int) { log("durum=" + listOf("BOŞ","TAMPON","HAZIR","BİTTİ")[state] + " try=$attempt") }
            override fun onVideoInputFormatChanged(t: AnalyticsListener.EventTime, f: Format, r: DecoderReuseEvaluation?) { log("video ${f.width}x${f.height} ${f.sampleMimeType} ${f.codecs}") }
            override fun onAudioInputFormatChanged(t: AnalyticsListener.EventTime, f: Format, r: DecoderReuseEvaluation?) { log("ses ${f.sampleMimeType} ${f.sampleRate}Hz") }
            override fun onVideoDecoderInitialized(t: AnalyticsListener.EventTime, n: String, ms: Long, d: Long) { log("çözücü $n") }
            override fun onRenderedFirstFrame(t: AnalyticsListener.EventTime, o: Any, ms: Long) { gotFrame = true; log("İLK KARE ÇİZİLDİ (yöntem ${tr.mode})") }
            override fun onVideoCodecError(t: AnalyticsListener.EventTime, e: Exception) { log("çözücü HATA ${e.message}") }
            override fun onLoadError(t: AnalyticsListener.EventTime, li: LoadEventInfo, d: MediaLoadData, e: java.io.IOException, w: Boolean) { log("yükleme HATA ${e.javaClass.simpleName} ${e.message?.take(60)}") }
            override fun onDroppedVideoFrames(t: AnalyticsListener.EventTime, n: Int, ms: Long) { log("atılan kare $n") }
        })
        view.player = p
        val item = MediaItem.fromUri(tr.src.url)
        if (tr.mode == 0) {
            val ms: MediaSource = HlsMediaSource.Factory(http).setAllowChunklessPreparation(true).createMediaSource(item)
            p.setMediaSource(ms)
        } else p.setMediaItem(item)
        p.prepare(); p.playWhenReady = true
        player = p
        val tick = object : Runnable { override fun run() {
            if (myToken != token) return
            val dc = p.videoDecoderCounters
            dc?.ensureUpdated()
            log("t pos=${p.currentPosition / 1000}s buf=${(p.bufferedPosition - p.currentPosition) / 1000}s giris=${dc?.queuedInputBufferCount} cikis=${dc?.renderedOutputBufferCount} dusen=${dc?.droppedBufferCount} atlanan=${dc?.skippedOutputBufferCount} ses=${p.audioFormat?.sampleMimeType}")
            handler.postDelayed(this, 3000)
        } }
        handler.postDelayed(tick, 3000)
        handler.postDelayed({
            if (myToken == token && !gotFrame && attempt + 1 < tries.size) { log("9 sn kare yok → sıradaki yöntem"); attempt++; play() }
        }, 9000)
    }

    override fun onStart() { super.onStart(); start() }
    override fun onStop() { super.onStop(); token++; player?.release(); player = null; view.player = null }
}
