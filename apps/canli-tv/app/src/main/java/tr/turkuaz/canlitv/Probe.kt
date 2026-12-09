package tr.turkuaz.canlitv

import android.content.Context
import android.graphics.SurfaceTexture
import android.os.Handler
import android.os.Looper
import android.view.Surface
import androidx.media3.common.PlaybackException
import androidx.media3.common.Player
import androidx.media3.exoplayer.ExoPlayer
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicBoolean

/** Ekransız gerçek oynatma testi: ilk video karesi çizilirse (veya ses/video 3 sn ilerlerse) kanal "açılıyor" sayılır. */
object Probe {
    private val main = Handler(Looper.getMainLooper())

    fun play(ctx: Context, src: Src, mode: Int, timeoutMs: Long = 14000): String? {
        val ok = AtomicBoolean(false)
        val why = java.util.concurrent.atomic.AtomicReference<String>("zaman aşımı")
        val done = CountDownLatch(1)
        var player: ExoPlayer? = null
        var tex: SurfaceTexture? = null
        var surf: Surface? = null
        val poll = object : Runnable { override fun run() {
            val p = player ?: return
            if (p.isPlaying && p.currentPosition > 3000) { ok.set(true); done.countDown(); return }
            main.postDelayed(this, 500)
        } }
        main.post {
            try {
                val p = PlayerFactory.create(ctx.applicationContext, src, null, mode)
                player = p
                tex = SurfaceTexture(false).also { it.setDefaultBufferSize(1280, 720) }
                surf = Surface(tex)
                p.setVideoSurface(surf)
                p.volume = 0f
                p.addListener(object : Player.Listener {
                    override fun onRenderedFirstFrame() { ok.set(true); done.countDown() }
                    override fun onPlayerError(e: PlaybackException) { why.set(e.errorCodeName + " " + (e.cause?.message ?: "").take(60)); done.countDown() }
                })
                p.prepare(); p.playWhenReady = true
                main.postDelayed(poll, 1500)
            } catch (e: Exception) { done.countDown() }
        }
        done.await(timeoutMs, TimeUnit.MILLISECONDS)
        if (!ok.get()) {
            val snap = CountDownLatch(1)
            main.post {
                try {
                    val p = player
                    if (p != null) {
                        val g = p.currentTracks.groups.joinToString(",") { gr ->
                            val f = if (gr.length > 0) gr.getTrackFormat(0) else null
                            "${gr.type}:${f?.sampleMimeType}:" + (if (gr.isSupported) "destekli" else "DESTEKSİZ") + (if (gr.isSelected) "+" else "-")
                        }
                        why.set(why.get() + " | durum=${p.playbackState} konum=${p.currentPosition}ms tamp=${p.bufferedPosition}ms iz=[$g]")
                    }
                } catch (_: Exception) {}
                snap.countDown()
            }
            snap.await(2, TimeUnit.SECONDS)
        }
        val fin = CountDownLatch(1)
        main.post {
            main.removeCallbacks(poll)
            try { player?.release() } catch (_: Exception) {}
            try { surf?.release(); tex?.release() } catch (_: Exception) {}
            fin.countDown()
        }
        fin.await(3, TimeUnit.SECONDS)
        return if (ok.get()) null else why.get()
    }
}
