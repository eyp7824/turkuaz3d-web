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

    fun play(ctx: Context, src: Src, mode: Int, timeoutMs: Long = 14000): Boolean {
        val ok = AtomicBoolean(false)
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
                    override fun onPlayerError(e: PlaybackException) { done.countDown() }
                })
                p.prepare(); p.playWhenReady = true
                main.postDelayed(poll, 1500)
            } catch (e: Exception) { done.countDown() }
        }
        done.await(timeoutMs, TimeUnit.MILLISECONDS)
        val fin = CountDownLatch(1)
        main.post {
            main.removeCallbacks(poll)
            try { player?.release() } catch (_: Exception) {}
            try { surf?.release(); tex?.release() } catch (_: Exception) {}
            fin.countDown()
        }
        fin.await(3, TimeUnit.SECONDS)
        return ok.get()
    }
}
